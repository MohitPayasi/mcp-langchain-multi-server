from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP(
    name="weather",
    instructions="A weather server that provides weather information for a given location",
)


@mcp.tool()
async def get_weather(location:str)->str:
    """ It is used to get the weather information for a given location"""
    try:
        response= requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={location}&appid=YOUR_API_KEY")
        data= response.json()
        return f"The weather in {location} is {data['main']['temp']}°C"
    except Exception as e:
        return f"Error: {e}"

if __name__ =="__main__":
    mcp.run(transport="streamable-http")