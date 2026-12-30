# Assignment 2 — Sports

Python Fundamentals, Topic 11. Each record describes one athlete’s appearance in a league or friendly match. The starting dataset contains eight appearances by five athletes who scored 111 points in total.

## Run the tasks

Open the repository folder in VS Code and run each Python file from that folder using Python 3. All scripts use the standard library.

```sh
python task1.py
python task2.py
```

Continue in numerical order through `task12.py`. The repository includes the starting data in `records.txt` and `records.json`. Run `python dataset.py` to create `records.txt` if it is missing.

| Tasks | What they do |
| --- | --- |
| 1–3 | Read the full text, number the lines and convert the fields to dictionaries. |
| 4–5 | Search for a name or category and write point statistics to `summary.txt`. |
| 6–7 | Append a match and handle invalid scores. In Task 7, enter `q` to cancel. |
| 8–9 | Calculate an average and handle a zero count or a missing file. |
| 10–11 | Save and restore match data as JSON and remember a returning user. |
| 12 | Load the saved matches, add a record or cancel, and display the summary. |

## File handling

Each line in `records.txt` uses the format `name;category;status;value;code`. For example, `Aruzhan Sadykova;league;won;18;LEA-101` records 18 points in a league win.

The `with` block closes the file even if an error occurs. Reading one line at a time keeps memory use low for large files. Mode `a` adds a record at the end, while mode `w` replaces the previous contents.

Tasks 6 and 7 update the text file. Run Task 10 to copy those changes to JSON before starting Task 12. JSON keeps the records available after the program closes. Task 12 saves new matches to both files.
