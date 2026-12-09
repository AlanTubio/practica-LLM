from mcp.server.fastmcp import FastMCP

# Inicializa el servidor MCP
mcp = FastMCP("Calculadora")

@mcp.tool()
def sumar(a: float, b: float) -> float:
    """Suma dos números y devuelve el resultado."""
    return a + b

@mcp.tool()
def multiplicar(a: float, b: float) -> float:
    """Multiplica dos números y devuelve el resultado."""
    return a * b

if __name__ == "__main__":
    # Inicia el servidor usando transporte estándar (stdio)
    mcp.run()

