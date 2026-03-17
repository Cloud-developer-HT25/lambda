import json

from responses import sendResponse

def lambda_handler(event, context):
    todos = [
        { "id": 1, "title": "Köp kaffe", "done": False },
        { "id": 2, "title": "Köp kaka", "done": False },
    ]


    print("Received event: ", json.dumps(event, indent=2))
    path = event.get("requestContext").get("http").get("path")
    method = event.get("requestContext").get("http").get("method")

    if path == "/todos" and method == "GET":
        return sendResponse(200, todos)
    if path == "/todos" and method == "POST":
        body = json.loads(event.get("body"))
        new_todo = {
            "id": len(todos) + 1,
            "title": body.get("title"),
            "done": False
        }
        todos.append(new_todo)
        return sendResponse(201, new_todo)