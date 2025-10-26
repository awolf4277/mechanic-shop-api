from flask import request, jsonify
from . import api
from models import db, WorkOrder, WorkOrderLine, WorkOrderStatus, LineType
from schemas import WorkOrderSchema, WorkOrderLineSchema

wo_schema = WorkOrderSchema()
wos_schema = WorkOrderSchema(many=True)
line_schema = WorkOrderLineSchema()
lines_schema = WorkOrderLineSchema(many=True)

@api.get("/work_orders")
def list_work_orders():
    status = request.args.get("status")
    q = WorkOrder.query
    if status:
        q = q.filter(WorkOrder.status == status)
    q = q.order_by(WorkOrder.created_at.desc()).all()
    return wos_schema.jsonify(q)

@api.post("/work_orders")
def create_work_order():
    data = request.get_json() or {}
    wo = WorkOrder(
        customer_id=data["customer_id"],
        vehicle_id=data["vehicle_id"],
        technician_id=data.get("technician_id"),
        notes=data.get("notes"),
        status=data.get("status", WorkOrderStatus.OPEN),
    )
    db.session.add(wo)
    db.session.commit()
    return wo_schema.jsonify(wo), 201

@api.get("/work_orders/<int:wid>")
def get_work_order(wid):
    wo = WorkOrder.query.get_or_404(wid)
    return wo_schema.jsonify(wo)

@api.post("/work_orders/<int:wid>/lines")
def add_line(wid):
    wo = WorkOrder.query.get_or_404(wid)
    data = request.get_json() or {}
    line = WorkOrderLine(
        work_order_id=wo.id,
        line_type=data.get("line_type", LineType.SERVICE),
        description=data["description"],
        qty=float(data.get("qty", 1.0)),
        unit_price=float(data.get("unit_price", 0.0)),
        taxable=bool(data.get("taxable", True)),
    )
    db.session.add(line)
    wo.recompute_totals()
    db.session.commit()
    return line_schema.jsonify(line), 201

@api.delete("/work_orders/<int:wid>/lines/<int:lid>")
def remove_line(wid, lid):
    wo = WorkOrder.query.get_or_404(wid)
    line = WorkOrderLine.query.get_or_404(lid)
    if line.work_order_id != wo.id:
        return jsonify({"error": "Line not in this work order"}), 400
    db.session.delete(line)
    wo.recompute_totals()
    db.session.commit()
    return jsonify({"deleted": True, "work_order_id": wo.id})

@api.patch("/work_orders/<int:wid>/status")
def update_status(wid):
    wo = WorkOrder.query.get_or_404(wid)
    data = request.get_json() or {}
    new_status = data.get("status")
    if new_status:
        wo.status = new_status
        db.session.commit()
    return wo_schema.jsonify(wo)

@api.post("/work_orders/<int:wid>/recompute")
def recompute(wid):
    wo = WorkOrder.query.get_or_404(wid)
    wo.recompute_totals()
    db.session.commit()
    return wo_schema.jsonify(wo)
