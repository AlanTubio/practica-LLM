import asyncio
import ollama
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

MODELO_LOCAL = "qwen2.5:1.5b"

async def main():
    # 1. Configura cómo lanzar tu servidor MCP local
    server_params = StdioServerParameters(
        command="python",
        args=["calculadora.py"],
    )

    # 2. Conecta al servidor MCP por entrada/salida estándar (stdio)
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # 3. Descubre las tools del MCP y adáptalas al formato de Ollama
            mcp_tools = await session.list_tools()
            ollama_tools = [
                {
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description,
                        "parameters": tool.inputSchema,
                    },
                }
                for tool in mcp_tools.tools
            ]

            # 4. Envía la pregunta al LLM local ofreciéndole las tools
            mensajes = [{"role": "user", "content": "¿Cuánto es 458 por 39?"}]
            respuesta = ollama.chat(
                model=MODELO_LOCAL,
                messages=mensajes,
                tools=ollama_tools,
            )

            # 5. Si el modelo decide usar una tool, ejecútala en el servidor MCP
            if respuesta.message.tool_calls:
                mensajes.append(respuesta.message)

                for call in respuesta.message.tool_calls:
                    nombre_tool = call.function.name
                    argumentos = call.function.arguments
                    print(f"[LLM pide ejecutar]: {nombre_tool}({argumentos})")

                    # Llama al servidor MCP
                    resultado = await session.call_tool(nombre_tool, arguments=argumentos)
                    texto_resultado = resultado.content[0].text
                    print(f"[Servidor MCP devuelve]: {texto_resultado}")

                    # Devuelve el resultado al historial del modelo
                    mensajes.append({
                        "role": "tool",
                        "content": texto_resultado,
                    })

                # 6. Pide al modelo la respuesta final con el dato calculado
                respuesta_final = ollama.chat(
                    model=MODELO_LOCAL,
                    messages=mensajes,
                )
                print("\nRespuesta final:", respuesta_final.message.content)
            else:
                print("Respuesta directa:", respuesta.message.content)

if __name__ == "__main__":
    asyncio.run(main())

