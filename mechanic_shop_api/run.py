from app import create_app

# Create the Flask app using the factory pattern
app = create_app()

if __name__ == "__main__":
    # Run development server with auto-reload and debug logging
    app.run(
        host="0.0.0.0",  # accessible from localhost or LAN
        port=5000,       # default Flask port
        debug=True       # enables hot reload and error debugger
    )
