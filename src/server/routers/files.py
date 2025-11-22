import os
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter(prefix="/api/files", tags=["files"])

class FileContent(BaseModel):
    path: str
    content: str

class FileItem(BaseModel):
    name: str
    path: str
    type: str  # "file" or "directory"
    children: Optional[List['FileItem']] = None

@router.get("/list")
async def list_files(path: str = "."):
    """List files in a directory (recursive or flat - simple flat for now)."""
    abs_path = os.path.abspath(path)
    if not os.path.exists(abs_path):
        raise HTTPException(status_code=404, detail="Path not found")
    
    items = []
    try:
        for entry in os.scandir(abs_path):
            items.append({
                "name": entry.name,
                "path": entry.path,
                "type": "directory" if entry.is_dir() else "file"
            })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    return items

@router.get("/read")
async def read_file(path: str):
    """Read file content."""
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="File not found")
    
    try:
        with open(path, "r") as f:
            return {"content": f.read()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/save")
async def save_file(file: FileContent):
    """Save content to a file."""
    try:
        os.makedirs(os.path.dirname(file.path), exist_ok=True)
        with open(file.path, "w") as f:
            f.write(file.content)
        return {"status": "success", "path": file.path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
