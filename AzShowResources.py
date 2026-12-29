#!/usr/bin/env python3
import json
import subprocess
import sys
import time
from tqdm import tqdm

## Check length to avoid invoking without an arg
if len(sys.argv) < 2:
    print("Usage: python3 AzShowResource.py <subscription>")
    print("Note Az CLI is required. Ensure yu are logged in first by using `az login --cli`")

## Pass in subscription from arg and get list of all resources in subscription via invoking `az resource list --subscription <subscription> --output json`
subscription = sys.argv[1]
azResponse = json.loads(subprocess.check_output(["/usr/bin/az", "resource", "list", "--subscription", subscription, "--output", "json"], text=True))

## Parse JSON response for each object ID discovered in subscription. Place it into a list
objectList = [object["id"] for object in azResponse]

## For each object in parsed object list, append details to object list
objectResponse = []
for objectId in tqdm(objectList, desc="Scanning"):
    objectResponse.append(json.loads(subprocess.check_output(["/usr/bin/az", "resource", "show", "--ids", objectId, "--output", "json"], text=True)))

## Write object list to JSON file `azshowresource-<subscription>-<unixTimestamp>.json`
with open (str("azshowresource-"+subscription+"-"+str(time.time())+".json"), "a", encoding="utf-8") as file:
        file.writelines(json.dump(objectResponse, indent=2))