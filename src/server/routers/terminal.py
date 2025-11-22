import asyncio
import os
import pty
import fcntl
import struct
import termios
from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter(prefix="/api/terminal", tags=["terminal"])

@router.websocket("/ws")
async def terminal_websocket(websocket: WebSocket):
    await websocket.accept()
    
    # Create a pseudo-terminal
    master_fd, slave_fd = pty.openpty()
    
    # Start a shell
    shell = os.environ.get("SHELL", "/bin/bash")
    process = asyncio.create_subprocess_exec(
        shell,
        stdin=slave_fd,
        stdout=slave_fd,
        stderr=slave_fd,
        preexec_fn=os.setsid
    )
    
    proc = await process
    os.close(slave_fd)

    async def read_from_pty():
        """Read from PTY and send to WebSocket."""
        try:
            while True:
                await asyncio.sleep(0.01)
                data = os.read(master_fd, 1024)
                if not data:
                    break
                await websocket.send_text(data.decode(errors="ignore"))
        except Exception:
            pass

    async def write_to_pty():
        """Read from WebSocket and write to PTY."""
        try:
            while True:
                data = await websocket.receive_text()
                os.write(master_fd, data.encode())
        except WebSocketDisconnect:
            pass
        except Exception:
            pass

    # Run read/write tasks
    read_task = asyncio.create_task(read_from_pty())
    write_task = asyncio.create_task(write_to_pty())

    try:
        await asyncio.gather(read_task, write_task)
    except Exception:
        pass
    finally:
        read_task.cancel()
        write_task.cancel()
        os.close(master_fd)
        if proc.returncode is None:
            proc.terminate()
