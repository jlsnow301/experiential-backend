#!/bin/bash

echo "Writing env variables"
# Get all environment variables that start with 'APP_' and write them to .env
env | grep '^APP_' | sed 's/^APP_//' > .env
echo "Successfully created .env file"
