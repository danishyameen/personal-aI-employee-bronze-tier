#!/usr/bin/env python3
"""
File System Watcher for Core Personal AI Agent
Monitors /Inbox/ for new files and moves them to /Needs_Action/ with metadata
"""

import time
import logging
import shutil
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


class DropFolderHandler(FileSystemEventHandler):
    """Handles file system events for the drop folder."""

    def __init__(self, inbox_path, needs_action_path):
        self.inbox_path = Path(inbox_path)
        self.needs_action_path = Path(needs_action_path)

        # Set up logging
        import os
        log_dir = Path("../../Logs")
        log_dir.mkdir(exist_ok=True)  # Create Logs directory if it doesn't exist
        log_file = log_dir / "watcher.log"

        logging.basicConfig(
            filename=str(log_file),
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

    def on_created(self, event):
        """Handle file creation events."""
        if event.is_directory:
            return

        file_path = Path(event.src_path)

        # Log the detected file
        logging.info(f"New file detected: {file_path}")

        try:
            # Process non-directory files only
            if file_path.is_file():
                self.process_file(file_path)
        except Exception as e:
            logging.error(f"Error processing file {file_path}: {str(e)}")

    def process_file(self, file_path):
        """Process a new file by copying to Needs_Action and creating metadata."""
        # Get file information
        original_name = file_path.name
        file_size = file_path.stat().st_size
        timestamp = time.time()

        # Copy file to Needs_Action with FILE_ prefix
        new_file_name = f"FILE_{original_name}"
        destination_path = self.needs_action_path / new_file_name

        # Copy the file
        shutil.copy2(file_path, destination_path)
        logging.info(f"Copied {original_name} to Needs_Action as {new_file_name}")

        # Create metadata .md file
        metadata_file_name = f"FILE_{original_name.replace('.', '_')}.md"
        metadata_path = self.needs_action_path / metadata_file_name

        # Create the metadata content
        metadata_content = f"""---
type: file_drop
original_name: {original_name}
original_path: {str(file_path)}
size_bytes: {file_size}
detected_at: {time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(timestamp))}
processed_by: filesystem_watcher
status: new
---

# File Drop Notification

## Summary
New file dropped for processing: {original_name}

## Details
- Original file: {original_name}
- Size: {file_size} bytes
- Detected at: {time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(timestamp))}
- Source: Inbox

## Actions Required
- [ ] Review file content for processing requirements
- [ ] Determine processing priority
- [ ] Execute appropriate action based on file type/content
- [ ] Update status after processing

## Next Steps
This file has been automatically moved from Inbox to Needs_Action for processing by the Core Personal AI Agent.
"""

        # Write the metadata file
        with open(metadata_path, 'w', encoding='utf-8') as f:
            f.write(metadata_content)

        logging.info(f"Created metadata file: {metadata_file_name}")

        # Clean up original file from Inbox if needed (optional)
        # file_path.unlink()  # Uncomment if you want to move instead of copy


def main():
    """Main function to run the file system watcher."""
    # Define paths
    inbox_path = Path("Inbox")
    needs_action_path = Path("Needs_Action")

    # Create paths if they don't exist
    inbox_path.mkdir(exist_ok=True)
    needs_action_path.mkdir(exist_ok=True)

    # Create event handler
    event_handler = DropFolderHandler(inbox_path, needs_action_path)

    # Create observer
    observer = Observer()
    observer.schedule(event_handler, str(inbox_path), recursive=False)

    # Start the observer
    observer.start()
    logging.info("File system watcher started, monitoring Inbox folder")

    print("File system watcher started. Monitoring Inbox folder for new files...")
    print("Press Ctrl+C to stop the watcher.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        logging.info("File system watcher stopped by user")
        print("\nFile system watcher stopped.")

    observer.join()


if __name__ == "__main__":
    main()