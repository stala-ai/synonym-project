#!/bin/bash

echo "Starting Git upload..."

git add .

git commit -m "Update project files"

git push origin main

echo "Upload completed!"

