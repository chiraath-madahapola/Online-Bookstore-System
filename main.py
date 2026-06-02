from ui import ApplicationMenu

def main():
    app = ApplicationMenu()
    try:
        app.start()
    except KeyboardInterrupt:
        print("\nExiting Library System. Goodbye!")

if __name__ == "__main__":
    main()
