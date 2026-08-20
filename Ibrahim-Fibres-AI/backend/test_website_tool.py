from app.tools.website_tool import WebsiteTool


tool = WebsiteTool()

result = tool.fetch_page()

print("=" * 60)

if result["success"]:

    print("Website:", result["source"])
    print()
    print("Content preview:")
    print(result["content"][:3000])

else:

    print("ERROR:")
    print(result["error"])