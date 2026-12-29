#!/usr/bin/env python3
import json
import subprocess
import sys
import time
from tqdm import tqdm

## Parse all objects in subscription
def parseResourceList(resourceListPath):
    with open (resourceListPath, "r", encoding="utf-8") as file:
        resourceList = json.load(file)
    resourceObjectsList = [[],[],[]] #Nested list: subscription, resourceGroups, providers/resource-type(?), resourceName
    for object in resourceList:
        resourceObjectList[][][][] = ## this is where you got up to last time
    return resourceObjectsList

## Read and list out all StorageAccount objects in subscription
def getStorageAccount