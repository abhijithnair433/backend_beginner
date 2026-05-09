import argparse
import os
import json

def valid_path(path):
    return os.path.exists(path)


def add(args):
    if valid_path("data.json") == False:
        with open("data.json", "w") as f:
            json.dump({
                "tasks":[]
            }, f)
    else:

        with open("data.json", "r") as file:
            json_data = json.load(file)

        temp = args.add[0]
        data = {
            "id":len(json_data["tasks"])+1,
            "description": f"{temp}",
            "status": "todo",
            "createdAt":2,
            "updatedAt":2,
        }

        json_data["tasks"].append(data)


        json_str = json.dumps(json_data, indent=4)
        with open("data.json", "w") as f:
            f.write(json_str)
        print(f"Task added succesfully win (ID:{data["id"]})")
          

def update(args):
    with open("data.json", "r") as file:
        json_data = json.load(file)
    
    input_id = int(args.update[0])
    input_desc = args.update[1]


    for task in json_data["tasks"]:
         if task["id"] == input_id:
              task["description"] = f"{input_desc}"
              task["updatedAt"] = "curr_time"
              break
         
    
    json_str = json.dumps(json_data, indent=4)
    with open("data.json", "w") as f:
        f.write(json_str)
    print("successful updation")
              

def delete(args):
    with open("data.json", "r") as file:
        json_data = json.load(file)
    
    input_id = int(args.delete[0])

    for task in json_data["tasks"]:
         if task["id"] == input_id:
              task.clear()
         
    
    json_str = json.dumps(json_data, indent=4)
    with open("data.json", "w") as f:
        f.write(json_str)
    print("successful deletion")
    

def mark_in_progress(args):
    with open("data.json", "r") as file:
        json_data = json.load(file)
    
    input_id = int(args.markinprogress[0])

    for task in json_data["tasks"]:
         if task["id"] == input_id:
             task["status"] = "in-progress"

    json_str = json.dumps(json_data, indent=4)
    with open("data.json", "w") as f:
        f.write(json_str)
    print("successful progress updation")


def mark_done(args):
    with open("data.json", "r") as file:
        json_data = json.load(file)
    
    input_id = int(args.markdone[0])

    for task in json_data["tasks"]:
         if task["id"] == input_id:
             task["status"] = "in-progress"

    json_str = json.dumps(json_data, indent=4)
    with open("data.json", "w") as f:
        f.write(json_str)
    print("successful progress updation")


def list_item(args):
    with open("data.json", "r") as file:
        json_data = json.load(file)

    
    input_status = args.list

    if input_status == "all":
        for task in json_data["tasks"]:
            if "description" not in task:
                continue
            print(task["description"])

    elif input_status == "todo":
        for task in json_data["tasks"]:
            if "status" not in task:
                continue
            if task["status"] == "todo":
                print(task["description"])

    elif input_status == "done":
        for task in json_data["tasks"]:
            if "status" not in task:
                continue
            if task["status"] == "done":
                print(task["description"])
                
    elif input_status == "in-progress":
        for task in json_data["tasks"]:
            if "status" not in task:
                continue
            if task["status"] == "in-progress":
                print(task["description"])

  

parser = argparse.ArgumentParser(description = "An addition program")


parser.add_argument("-a", "--add", type = str, nargs = "*",
                        metavar = "new_task", default = None,
                        help = "add a new task into json file")

parser.add_argument("-u", "--update", type = str, nargs = "*",
                        metavar = "task", default = None,
                        help = "update a task into json file")

parser.add_argument("-d", "--delete", type = str, nargs = 1,
                        metavar = "del_task", default = None,
                        help = "delete a task from json file")

parser.add_argument("-mp", "--markinprogress", type = str, nargs = 1,
                        metavar = "new_task", default = None,
                        help = "mark progress of a task as in-progress")

parser.add_argument("-md", "--markdone", type = str, nargs = 1,
                        metavar = "new_task", default = None,
                        help = "mark progress of a task as done")

parser.add_argument("-ls", "--list", type = str, nargs = "?",
                        metavar = "new_task", default = "all",const="all",
                        help = "list all tasks or list by task done, todo, in-progress")



args = parser.parse_args()


if args.add != None:
    add(args)
elif args.update != None:
    update(args)
elif args.delete != None:
    delete(args)
elif args.markinprogress != None:
    mark_in_progress(args)
elif args.markdone != None:
    mark_done(args)
elif args.list != None:
    list_item(args)

