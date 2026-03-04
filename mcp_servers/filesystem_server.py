"""
FastMCP File System Server
==========================
Exposes file-system tools (read, write, list directory) over the MCP
protocol using stdio transport. This server is launched as a subprocess
by the LangGraph agent via MultiServerMCPClient.
"""

import os
from fastmcp import FastMCP

# ---------------------------------------------------------------------------
# Create FastMCP server instance
# ---------------------------------------------------------------------------
mcp = FastMCP("FileSystem Tools")


# ---------------------------------------------------------------------------
# Tools
# ---------------------------------------------------------------------------

@mcp.tool()
def read_file(file_path: str) -> str:
    """Read and return the contents of a file at the given path.

    Args:
        file_path: Absolute or relative path to the file to read.

    Returns:
        The full text content of the file.
    """
    try:
        resolved = os.path.abspath(file_path)
        with open(resolved, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"Error: File not found — {file_path}"
    except PermissionError:
        return f"Error: Permission denied — {file_path}"
    except Exception as e:
        return f"Error reading file: {e}"


@mcp.tool()
def write_file(file_path: str, content: str) -> str:
    """Write content to a file, creating it if it doesn't exist.

    Args:
        file_path: Absolute or relative path to the file to write.
        content:   The text content to write into the file.

    Returns:
        A success or error message.
    """
    try:
        resolved = os.path.abspath(file_path)
        os.makedirs(os.path.dirname(resolved), exist_ok=True)
        with open(resolved, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Successfully wrote {len(content)} characters to {resolved}"
    except PermissionError:
        return f"Error: Permission denied — {file_path}"
    except Exception as e:
        return f"Error writing file: {e}"


@mcp.tool()
def list_directory(directory_path: str = ".") -> str:
    """List all files and subdirectories in the given directory.

    Args:
        directory_path: Path to the directory to list (defaults to cwd).

    Returns:
        A formatted listing of directory contents with type indicators.
    """
    try:
        resolved = os.path.abspath(directory_path)
        entries = os.listdir(resolved)
        if not entries:
            return f"Directory '{resolved}' is empty."

        lines: list[str] = [f"Contents of {resolved}:\n"]
        for entry in sorted(entries):
            full = os.path.join(resolved, entry)
            if os.path.isdir(full):
                lines.append(f"  📁 {entry}/")
            else:
                size = os.path.getsize(full)
                lines.append(f"  📄 {entry}  ({size} bytes)")
        return "\n".join(lines)
    except FileNotFoundError:
        return f"Error: Directory not found — {directory_path}"
    except PermissionError:
        return f"Error: Permission denied — {directory_path}"
    except Exception as e:
        return f"Error listing directory: {e}"


# ---------------------------------------------------------------------------
# Entry point — run the server with stdio transport
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    mcp.run(transport="stdio")
