# Lightweight File Sharing Server

This project is a simple Python-based file sharing app for devices on the same local network.

It starts a small web server, serves a browser interface, lets users upload files, and shows a list of shared files that can be downloaded by other devices on the network.

## What It Does

- Runs a lightweight HTTP server using Python's standard library
- Serves a web page for uploading and downloading files
- Stores uploaded files in an `uploads/` folder
- Shows available shared files in the browser
- Makes the app reachable from other devices on the same local network

## Project Files

- `server.py` - the Python server
- `index.html` - the web interface
- `uploads/` - created automatically to store uploaded files

## Requirements

- Python 3
- A browser
- Devices connected to the same network if you want to share across phones, tablets, or other computers

No external Python packages are required.

## How To Run

1. Open a terminal in the project folder.
2. Start the server:

```bash
python3 server.py
```

3. After the server starts, it prints two addresses:

- Local address: `http://localhost:9999`
- Network address: `http://<your-local-ip>:9999`

4. Open one of those addresses in a browser.

Use `localhost` on the same computer. Use the network address on another device connected to the same Wi-Fi or LAN.

## How To Use

1. Open the web page in your browser.
2. Click the file input and choose a file.
3. Click `Upload File`.
4. Wait for the success message.
5. The uploaded file appears in the file list.
6. Click `Download` beside any file to save it.

## How File Sharing Works

When a file is uploaded:

- the server receives it through the `/upload` endpoint
- the file is saved inside the `uploads/` directory
- a timestamp is added to the filename to reduce the chance of overwriting an existing file

The browser checks the file list regularly and updates the shared files section automatically.

## API Endpoints

- `GET /` - loads the web interface
- `GET /api/files` - returns the list of uploaded files in JSON format
- `POST /upload` - uploads a file
- `GET /uploads/<filename>` - downloads a shared file

## Notes

- The server listens on port `9999`
- Uploaded files are available to anyone on the same network who can open the server address
- The app is designed for lightweight local sharing, not for public internet deployment
- CORS headers are enabled, which allows requests from other origins if needed

## Example

If your computer's local IP address is `192.168.1.15`, another device on the same network can open:

```text
http://192.168.1.15:9999
```

## Stopping The Server

Press `Ctrl + C` in the terminal.

## Limitations

- This is a basic local sharing tool and does not include authentication
- Files are stored directly on disk without encryption
- The current interface allows selecting multiple files in the browser, but the upload logic handles one file submission at a time

## Summary

This software is useful when you want a very small, easy-to-run file sharing tool written in Python. It works well for quickly moving files between devices on the same local network without installing extra dependencies.
