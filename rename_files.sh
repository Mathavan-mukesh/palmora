#!/bin/bash

# Find and rename all files with @ver= or ?ver= in their names
# This script removes the version parameter from the actual filename

cd /home/maddy/project/emirates.wpresidence.net

echo "Renaming files in wp-content..."
find wp-content -type f -name "*@ver=*" | while read file; do
    newname=$(echo "$file" | sed 's/@ver=[^/]*//g')
    if [ "$file" != "$newname" ]; then
        mv "$file" "$newname"
        echo "Renamed: $file -> $newname"
    fi
done

find wp-content -type f -name "*?ver=*" | while read file; do
    newname=$(echo "$file" | sed 's/?ver=[^/]*//g')
    if [ "$file" != "$newname" ]; then
        mv "$file" "$newname"
        echo "Renamed: $file -> $newname"
    fi
done

echo "Renaming files in wp-includes..."
find wp-includes -type f -name "*@ver=*" | while read file; do
    newname=$(echo "$file" | sed 's/@ver=[^/]*//g')
    if [ "$file" != "$newname" ]; then
        mv "$file" "$newname"
        echo "Renamed: $file -> $newname"
    fi
done

find wp-includes -type f -name "*?ver=*" | while read file; do
    newname=$(echo "$file" | sed 's/?ver=[^/]*//g')
    if [ "$file" != "$newname" ]; then
        mv "$file" "$newname"
        echo "Renamed: $file -> $newname"
    fi
done

echo "Done renaming files!"
