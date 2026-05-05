from langchain.tools import tool

# TODO: Finalizar essa tool
@tool
def search_obsidian(query: str, context_length: int = 100):
    """
    A obsidian search for documents matching a specific text query across all files in the vault.

    Args:
    - query: string | Text to a simple query in obsidian
    - context_length: int | How much context to return around the matching string (default: 100)
    """
    return "Retorno do obsidian"
