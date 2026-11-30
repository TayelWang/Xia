# Import
import sys
import os
import textwrap
import random
from datetime import datetime


# Statement
my_courses= []
todo_list = []
users= {}
current_user=""
input_path =sys.argv[1]
output_path =sys.argv[2]


# Utility function
def add_course(courselist,course):
    courselist.append(course)

def remove_course(courselist,code):
    fd = search_code(courselist,code)
    if fd is None:
        input("Course not exist\nPress return to continue")
        return False
    courselist.remove(fd)
    return True

def search_code(courselist,code):
    target_code=code.upper()
    for tmp in courselist:
        if tmp["course_code"].upper()==target_code:
            return tmp       #return the staff or None
    return None

def search_keyword(courselist,keyword):
    kw = keyword.lower()
    out=[]
    for tmp in courselist:
        if kw in tmp["course_title"].lower():
            out.append(tmp)
    return out


# File/System Function pls place here
def read_input(path):
    f = open(path)

    line_no = 0
    for line in f:
        line_no=line_no+1
        text = line.strip()
        if text=="":
            continue
        attri = text.split("|")
        # C|username|code|title|term|professor|status|remark
        if len(attri) != 8 or attri[0] != "C":
            continue
        username, code, title, term, professor, status, remark = attri[1:]
        level = 0
        for i in code:
            if i.isdigit():
                level = int(i) * 1000
                break

        add_course(my_courses, {
            "username": username.strip(),
            "course_code": code.strip(),
            "course_title": title.strip(),
            "credit": 3,
            "course_level": level,
            "term": term.strip(),
            "professor": professor.strip(),
            "status": status.strip(),
            "remark": remark.strip()
        })
    f.close()

def save_input():
    kept = []
    f = open(input_path, "r")
    for line in f:
        text = line.strip()
        if text == "":
            continue
        attri = text.split("|")
        if attri[0] == "U":
            continue
        if attri[0] == "C" and len(attri) >= 2 and attri[1] == current_user:
            continue
        if attri[0] == "T" and len(attri) >= 2 and attri[1].strip() == current_user:
            continue
        kept.append(text)
    f.close()

    f = open(output_path, "w")
    for username in users:
        f.write("U|" + username + "|" + users[username] + "\n")
    for text in kept:
        f.write(text + "\n")
    for course in my_courses:
        line = "|".join([
            "C",
            course["username"],
            course["course_code"],
            course["course_title"],
            course["term"],
            course["professor"],
            course["status"],
            course["remark"],
        ])
        f.write(line + "\n")
    for item in todo_list:
        line = "|".join([
            "T",
            current_user,
            item["date"].strftime("%Y-%m-%d"),
            item["thing"],
            item["class_name"],
        ])
        f.write(line + "\n")
    f.close()

def load_users():
    users.clear()
    try:
        f = open(input_path, "r")
    except OSError:
        print("Cannot open input file: " + input_path)
        sys.exit()

    for line in f:
        line = line.strip()
        if line != "":
            parts = line.split("|")
            if len(parts) >= 3 and parts[0] == "U":
                # Second field is the username, third is the password.
                username = parts[1]
                password = parts[2]
                users[username] = password
    f.close()

def read_todos(path):
    f = open(path)
    today = datetime.now().date()
    for line in f:
        text = line.strip()
        if text == "":
            continue
        attri = text.split("|")
        if len(attri) != 5 or attri[0] != "T":
            continue
        if attri[1].strip() != current_user:
            continue
        try:
            event_date = datetime.strptime(attri[2].strip(), "%Y-%m-%d")
        except ValueError:
            continue
        if event_date.date() < today:
            continue
        todo_list.append({
            "date": event_date,
            "thing": attri[3].strip(),
            "class_name": attri[4].strip()
        })
    f.close()

def clear_screen():
    if os.name == "nt":
        os.system("cls")
    else:
        os.environ["TERM"] = "xterm-256color"    #pretend error alarm
        os.system("clear")


# core function pls put here in order
# 1 WANG
def courseinfo_function():

    print("                  ==MY COURSES==                     ")
    
    print("add courses(a)   remove courses(r)   specific info(s)\n")
    
    #show all of my courses
    for course in my_courses:
        print(f"{course['course_code']:<14}{course['course_title']}")
    print()
    print("Quit(q)")
    ch = input("What's next? ")

    if ch == "a":
        code = input("Input course code: ")
        level = 0
        for i in code:
            if i.isdigit():
                level = int(i) * 1000
                break
        add_course(my_courses, {
            "username": current_user,
            "course_code": code,
            "course_title": input("Input course name: "),
            "credit": 3,
            "course_level": level,
            "term": input("Input term: "),
            "professor": input("Input professor: "),
            "status": input("Input status: "),
            "remark": None
        })
        clear_screen()
        courseinfo_function()
    elif ch == "r":
        code = input("Input course code: ")
        if remove_course(my_courses, code):
            print("Removed")
        else:
            print("Course not found")
        clear_screen()
        courseinfo_function()
    elif ch == "s":
        string = input("Input course code or title: ")
        if string[-4].isdigit():
            tmp="cod"
        else:
            tmp="key"
        if tmp == "cod":
            fc = search_code(my_courses, string)
            if fc is None:
                print("Not found?")
            else:
                print("=========================================================")
                print(fc["course_code"])
                print(fc["course_title"])
                print("---------------------------------------------------------")
                print("Credit : ",fc["credit"],"\t","Level : ",fc["course_level"])
                print("Term : ",fc["term"])
                print("Prof : ",fc["professor"])
                print("Status : ",fc["status"])
                print("Remark : ",fc["remark"])
            input("Press to return")
        elif tmp == "key":
            fc = search_keyword(my_courses,string)
            if fc == []:
                print("Course not found")
            else:
                for course in fc:
                    print("=========================================================")
                    print(course["course_code"])
                    print(course["course_title"])
                    print("---------------------------------------------------------")
                    print("Credit : ",course["credit"],"\t","Level : ",course["course_level"])
                    print("Term : ",course["term"])
                    print("Prof : ",course["professor"])
                    print("Status : ",course["status"])
                    print("Remark : ",course["remark"])
                    print()
            input("Press Enter to go back")
        clear_screen()
        courseinfo_function()
    else:
        return

# 2 Li
# T|username|date|thing|class_name
def time_function():
    global todo_list

    def refresh_list():
        global todo_list
        today = datetime.now().date()
        kept = []
        for item in todo_list:
            event_day = item["date"].date()
            if event_day < today:
                print("Date has passed, removed: " + str(event_day) + "  " + item["thing"])
            else:
                kept.append(item)
        todo_list = kept

        print("\n===== Todo List =====")
        if len(todo_list) == 0:
            print("(empty)")
            print("-" * 50)
            return

        todo_list.sort(key=lambda item: item["date"])

        for item in todo_list:
            event_day = item["date"].date()
            line = str(event_day) + "\t\t" + item["thing"] + "\t\t" + item["class_name"]
            if event_day == today:
                print("\033[91m" + line + "\033[0m")
            else:
                print(line)
        print("-" * 50)

    print("To Do List")
    print("add new items (a) \t remove items (r) \t quit (q)")
    print("***********************************************************")
    refresh_list()

    while True:
        choice = input("any decision or quit (q): ").strip().lower()

        if choice == "q":
            print("Bye")
            break

        elif choice == "a":
            date_text = input("please put your date (YYYY-MM-DD): ").strip()
            thing = input("put the things: ").strip()
            class_name = input("put the class name: ").strip()

            try:
                event_date = datetime.strptime(date_text, "%Y-%m-%d")
            except ValueError:
                print("Wrong date format, please use YYYY-MM-DD")
                continue

            if "|" in thing or "|" in class_name:
                print("Please do not use |.")
                continue

            todo_list.append({
                "date": event_date,
                "thing": thing,
                "class_name": class_name
            })
            print("Added successfully")

        elif choice == "r":
            date_text = input("which day's item do you want to remove (YYYY-MM-DD): ").strip()
            same_day = []
            for item in todo_list:
                if str(item["date"].date()) == date_text:
                    same_day.append(item)

            if len(same_day) == 0:
                print("No item on this day")
                continue

            print("Items on " + date_text + ":")
            number = 1
            for item in same_day:
                print(str(number) + ". " + item["thing"] + " | " + item["class_name"])
                number = number + 1

            # One item on that day can be removed directly. More than one, ask which number.
            if len(same_day) == 1:
                target = same_day[0]
            else:
                number_text = input("Enter the number you want to delete (0 = cancel): ").strip()
                if number_text.isdigit() == False:
                    print("Invalid input")
                    continue
                number = int(number_text)
                if number == 0:
                    print("Cancelled")
                    continue
                if number < 1 or number > len(same_day):
                    print("No such number")
                    continue
                target = same_day[number - 1]

            todo_list.remove(target)
            print("Removed successfully")

        else:
            print("Unknown command, please type a / r / q")

        refresh_list()

# 3 Aiden Chen
def timetable_function():
    DAYS = ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")
    DAY_LOOKUP = {
        "sun":0, "sunday":0,
        "mon":1, "monday":1,
        "tue":2, "tuesday":2,
        "wed":3, "wednesday":3,
        "thu":4, "thursday":4,
        "fri":5, "friday":5,
        "sat":6, "saturday":6,
    }
    DEFAULT_START_HOUR = 8
    DEFAULT_END_HOUR = 21
    TIME_WIDTH = 13
    COLUMN_WIDTH = 20

    def cal_time(value):
        parts = value.strip().split(":")
        if len(parts) != 2:
            raise ValueError("time must use HH:MM format")
        hour_text, minute_text = parts
        if (not hour_text.isdigit()) or (not minute_text.isdigit()):
            raise ValueError("time must use HH:MM format")
        hour = int(hour_text)
        minute = int(minute_text)
        if hour > 23 or minute > 59:
            raise ValueError("time is outside the valid range")
        return hour * 60 + minute

    def new_meeting(day,start,end,location= ""):
        if not (0<=day<7):
            raise ValueError("day must be between 0 and 6")
        if cal_time(start) >= cal_time(end):
            raise ValueError("start time must be earlier than end time")
        return {
            "day": day,
            "start": start,
            "end": end,
            "location": location,
        }

    def new_course(code: str,title: str,meetings: list[dict]):
        return {
            "code": code,
            "title": title,
            "meetings": meetings,
        }

    def new_task(title: str,meeting: dict,note: str = ""):
        return {
            "title": title,
            "meeting": meeting,
            "note": note,
        }

    def new_event(kind,name,detail,meeting):
        return {
            "kind": kind,
            "name": name,
            "detail": detail,
            "meeting": meeting,
        }

    def new_conflict(first: dict, second: dict):
        return {
            "first": first,
            "second": second,
        }


    def new_manager() -> dict:
        return {
            "courses": [],
            "tasks": [],
        }


    def meeting_start_minutes(meeting: dict) -> int:
        return cal_time(meeting["start"])


    def meeting_end_minutes(meeting: dict) -> int:
        return cal_time(meeting["end"])


    def meetings_overlap(first: dict, second: dict) -> bool:
        return (
            first["day"] == second["day"]
            and meeting_start_minutes(first)
            < meeting_end_minutes(second)
            and meeting_start_minutes(second)
            < meeting_end_minutes(first)
        )


    def event_key(event: dict) -> tuple:
        meeting = event["meeting"]

        return (
            event["kind"],
            event["name"],
            event["detail"],
            meeting["day"],
            meeting["start"],
            meeting["end"],
            meeting["location"],
        )


    def add_timetable_course(manager: dict, course: dict) -> None:
        manager["courses"].append(course)


    def add_task(manager: dict, task: dict) -> None:
        manager["tasks"].append(task)


    def get_events(manager: dict) -> list[dict]:
        result = []

        for course in manager["courses"]:
            for meeting in course["meetings"]:
                result.append(
                    new_event(
                        "Course",
                        course["code"],
                        course["title"],
                        meeting,
                    )
                )

        for task in manager["tasks"]:
            result.append(
                new_event(
                    "Task",
                    task["title"],
                    task["note"],
                    task["meeting"],
                )
            )

        return result


    def conflicts_for(
        manager: dict,
        event: dict,
    ) -> list[dict]:
        result = []

        for existing in get_events(manager):
            if meetings_overlap(
                existing["meeting"],
                event["meeting"],
            ):
                result.append(
                    new_conflict(existing, event)
                )

        return result


    def find_conflicts(manager: dict) -> list[dict]:
        events = get_events(manager)
        result = []

        for i in range(len(events)):
            for j in range(i + 1, len(events)):
                if meetings_overlap(
                    events[i]["meeting"],
                    events[j]["meeting"],
                ):
                    result.append(
                        new_conflict(events[i], events[j])
                    )

        return result


    def wrap_text(text: str, width: int) -> list[str]:
        return textwrap.wrap(
            text,
            width=width,
            break_long_words=True,
        ) or [""]


    def event_in_hour(event: dict, hour: int) -> bool:
        meeting = event["meeting"]

        return (
            meeting_start_minutes(meeting)
            < (hour + 1) * 60
            and meeting_end_minutes(meeting)
            > hour * 60
        )


    def timetable_hours(
        events: list[dict],
    ):
        # -> tuple[int, int]
        if not events:
            return (
                DEFAULT_START_HOUR,
                DEFAULT_END_HOUR,
            )

        first = min(
            meeting_start_minutes(event["meeting"])
            for event in events
        )
        last = max(
            meeting_end_minutes(event["meeting"])
            for event in events
        )

        return (
            min(DEFAULT_START_HOUR, first // 60),
            max(
                DEFAULT_END_HOUR,
                (last + 59) // 60,
            ),
        )


    def build_timetable(manager: dict) -> str:
        events = get_events(manager)
        conflicted = set()

        for conflict in find_conflicts(manager):
            conflicted.add(
                event_key(conflict["first"])
            )
            conflicted.add(
                event_key(conflict["second"])
            )

        start_hour, end_hour = timetable_hours(events)

        separator = (
            "+"
            + "-" * TIME_WIDTH
            + "+"
            + "+".join(
                "-" * COLUMN_WIDTH
                for _ in DAYS
            )
            + "+"
        )

        lines = [
            "WEEKLY HOURLY TIMETABLE",
            separator,
            "|"
            + "Time".center(TIME_WIDTH)
            + "|"
            + "|".join(
                day.center(COLUMN_WIDTH)
                for day in DAYS
            )
            + "|",
            separator,
        ]

        for hour in range(start_hour, end_hour):
            cells = []

            for day in range(7):
                cell = []

                matching = sorted(
                    (
                        event
                        for event in events
                        if event["meeting"]["day"] == day
                        and event_in_hour(event, hour)
                    ),
                    key=lambda event: (
                        meeting_start_minutes(
                            event["meeting"]
                        )
                    ),
                )

                for event in matching:
                    warning = (
                        " !!"
                        if event_key(event) in conflicted
                        else ""
                    )
                    kind = (
                        "C"
                        if event["kind"] == "Course"
                        else "T"
                    )

                    cell.extend(
                        wrap_text(
                            f"[{kind}] "
                            f"{event['name']}{warning}",
                            COLUMN_WIDTH,
                        )
                    )

                    if event["detail"]:
                        cell.extend(
                            wrap_text(
                                event["detail"],
                                COLUMN_WIDTH,
                            )
                        )

                    if event["meeting"]["location"]:
                        cell.extend(
                            wrap_text(
                                event["meeting"]["location"],
                                COLUMN_WIDTH,
                            )
                        )

                    cell.append("-" * COLUMN_WIDTH)

                cells.append(cell or [""])

            row_height = max(
                len(cell)
                for cell in cells
            )
            label = (
                f"{hour:02d}:00-"
                f"{hour + 1:02d}:00"
            )

            for line_no in range(row_height):
                time_text = (
                    label
                    if line_no == 0
                    else ""
                )
                day_text = [
                    (
                        cell[line_no]
                        if line_no < len(cell)
                        else ""
                    ).ljust(COLUMN_WIDTH)
                    for cell in cells
                ]

                lines.append(
                    "|"
                    + time_text.ljust(TIME_WIDTH)
                    + "|"
                    + "|".join(day_text)
                    + "|"
                )

            lines.append(separator)

        lines.append(
            "[C] course    "
            "[T] personal task    "
            "!! time conflict"
        )

        return "\n".join(lines)


    def print_conflicts(
        conflicts: list[dict],
    ) -> None:
        if not conflicts:
            print("No time conflicts found.")
            return

        lines = ["WARNING: time conflicts found"]

        for conflict in conflicts:
            first = conflict["first"]
            second = conflict["second"]
            first_meeting = first["meeting"]
            second_meeting = second["meeting"]

            lines.append(
                f"  [{first['kind']}] {first['name']}"
            )
            lines.append(
                f"    {DAYS[first_meeting['day']]} "
                f"{first_meeting['start']}-"
                f"{first_meeting['end']}"
            )
            lines.append(
                f"  [{second['kind']}] {second['name']}"
            )
            lines.append(
                f"    {DAYS[second_meeting['day']]} "
                f"{second_meeting['start']}-"
                f"{second_meeting['end']}"
            )
            lines.append("")

        print("\033[91m" + "\n".join(lines) + "\033[0m")


    def ask(prompt: str) -> str:
        while True:
            value = input(prompt).strip()

            if value:
                return value

            print("Input cannot be empty.")


    def ask_day() -> int:
        print(
            "Days: 0/Sun, 1/Mon, 2/Tue, "
            "3/Wed, 4/Thu, 5/Fri, 6/Sat"
        )

        while True:
            value = input("Day: ").strip().lower()

            if value.isdigit():
                number = int(value)

                if 0 <= number <= 6:
                    return number

            if value in DAY_LOOKUP:
                return DAY_LOOKUP[value]

            print(
                "Invalid day. Enter Sun, Mon, Tue, "
                "Wed, Thu, Fri, Sat, or 0-6."
            )


    def ask_time(prompt: str) -> str:
        while True:
            value = input(prompt).strip()

            try:
                cal_time(value)
                return value
            except ValueError as exc:
                print(exc)


    def ask_end_time(start: str) -> str:
        while True:
            end = ask_time(
                "End time (HH:MM): "
            )

            if cal_time(end) > cal_time(start):
                return end

            print(
                "End time must be later than "
                "start time."
            )


    def read_task_flow(manager: dict) -> None:
        print("\nADD PERSONAL TASK")

        title = ask("Task title: ")
        day = ask_day()
        start = ask_time(
            "Start time (HH:MM): "
        )
        end = ask_end_time(start)
        note = input(
            "Task note (optional): "
        ).strip()

        task = new_task(
            title,
            new_meeting(day, start, end),
            note,
        )
        event = new_event(
            "Task",
            task["title"],
            task["note"],
            task["meeting"],
        )

        conflicts = conflicts_for(manager,event)
        add_task(manager, task)

        print(
            f"Task '{task['title']}' "
            "has been added."
        )
        print_conflicts(conflicts)


    def show_week(manager: dict) -> None:
        print()
        print(
            build_timetable(manager),
            flush=True,
        )

        conflicts = find_conflicts(manager)

        if conflicts:
            lines = [
                "WARNING: the current timetable "
                "contains conflicts"
            ]

            for conflict in conflicts:
                first = conflict["first"]
                second = conflict["second"]
                first_meeting = first["meeting"]
                second_meeting = second["meeting"]

                lines.append(
                    f"  [{first['kind']}] "
                    f"{first['name']} "
                    f"{DAYS[first_meeting['day']]} "
                    f"{first_meeting['start']}-"
                    f"{first_meeting['end']}"
                    f" <-> "
                    f"[{second['kind']}] "
                    f"{second['name']} "
                    f"{DAYS[second_meeting['day']]} "
                    f"{second_meeting['start']}-"
                    f"{second_meeting['end']}"
                )

            print("\033[91m" + "\n".join(lines) + "\033[0m")


    def list_data(manager: dict):
        print("\nCOURSES")

        if not manager["courses"]:
            print("  No courses entered.")

        for course in manager["courses"]:
            print(
                f"  {course['code']} - "
                f"{course['title']}"
            )

            for meeting in course["meetings"]:
                print(
                    f"    {DAYS[meeting['day']]} "
                    f"{meeting['start']}-"
                    f"{meeting['end']} "
                    f"{meeting['location']}"
                )

        print("\nPERSONAL TASKS")

        if not manager["tasks"]:
            print(
                "  No personal tasks entered."
            )

        for task in manager["tasks"]:
            meeting = task["meeting"]

            print(
                f"  {task['title']} - "
                f"{DAYS[meeting['day']]} "
                f"{meeting['start']}-"
                f"{meeting['end']}"
            )

            if task["note"]:
                print(
                    f"    {task['note']}"
                )


    courses = my_courses
    manager = new_manager()

    print("STUDENT TIMETABLE SETUP")

    total = len(courses)

    if total == 0:
        print(
            "No courses found in the "
            "input file."
        )
    else:
        print(
            f"{total} course(s) loaded "
            "from the input file."
        )

    for index, course in enumerate(courses,start=1):
        code = str(course.get("course_code", "")).strip().upper()
        title = str(course.get("course_title", "")).strip()

        if code == "":
            continue

        print(f"\nCourse {index} of {total}")
        print(f"{code} - {title}")

        day = ask_day()
        start = ask_time("Start time (HH:MM): ")
        end = ask_end_time(start)

        add_timetable_course(manager,new_course(code, title,[new_meeting(day, start, end)]))

    show_week(manager)

    while True:
        print("\nSTUDENT TIMETABLE MANAGER")
        print("1. View weekly timetable")
        print("2. Add a personal task")
        print("3. List courses and tasks")
        print("4. Show all conflicts")
        print("0. Exit")

        choice = input("Select: ").strip()

        if choice == "1":
            show_week(manager)
        elif choice == "2":
            read_task_flow(manager)
        elif choice == "3":
            list_data(manager)
        elif choice == "4":
            print()
            print_conflicts(find_conflicts(manager))
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Enter 0-4.")

# 4 t
def gen_function():
    GEN_COURSES = {
        "arts": [
            {"code": "GEN 1022AEF", "title": "Contemporary China 當代中國", "level": 1000, "lang": "English"},
            {"code": "GEN 2019ABF", "title": "Introduction to South China Studies 華南研究概論", "level": 2000,
             "lang": "Bilingual"},
            {"code": "GEN 1005ACF", "title": "Love in Literature 愛情與文學", "level": 1000, "lang": "中文"},
            {"code": "GEN 1013ACF", "title": "The Art of Humour and Daily Life 幽默語言與生活", "level": 1000,
             "lang": "中文"},
            {"code": "GEN 2001ACF", "title": "Hong Kong Literature and Society 香港文學與社會", "level": 2000,
             "lang": "中文"},
            {"code": "GEN 2005ACF", "title": "Discovering Cultures in China 中國文化探索", "level": 2000,
             "lang": "中文"},
            {"code": "GEN 1001ABF", "title": "Film and Popular Culture 電影與流行文化", "level": 1000,
             "lang": "Bilingual"},
            {"code": "GEN 1010ABF", "title": "The Art and Practice of Digital Photography 數碼攝影藝術與實踐",
             "level": 1000, "lang": "Bilingual"},
            {"code": "GEN 1011ABF", "title": "Colour, Culture and Art 色彩、文化與藝術", "level": 1000,
             "lang": "Bilingual"},
            {"code": "GEN 1012ACF", "title": "Women in Hong Kong Cantonese Films 香港粵語電影中的女性", "level": 1000,
             "lang": "中文"},
            {"code": "GEN 1016ACF", "title": "Perspectives on Japanese Anime and Manga Culture 日本動漫文化面面觀",
             "level": 1000, "lang": "中文"},
            {"code": "GEN 2003ABF", "title": "Science Fiction Films 科幻電影", "level": 2000, "lang": "Bilingual"},
            {"code": "GEN 2007AEF", "title": "Mobile Culture and Communication in the Digital Era ", "level": 2000,
             "lang": "English"},
            {"code": "GEN 1003ABF", "title": "Language, Society and Culture 語言、社會與文化", "level": 1000,
             "lang": "Bilingual"},
            {"code": "GEN 1024AEF", "title": "Creative English: Hong Kong Literature and Popular Culture ",
             "level": 1000, "lang": "English"},
            {"code": "GEN 1025AEF",
             "title": "Gender, Sexuality, and Intimacy in Modern Societies 現代社會的性別、性與親密關係", "level": 1000,
             "lang": "English"},
            {"code": "GEN 2002AEF", "title": "Highlights in World Civilizations 世界文明精粹", "level": 2000,
             "lang": "English"},
            {"code": "GEN 1020ACF", "title": "Cantonese Opera Culture: Appreciation and Experience 粵劇文化：導賞與體驗",
             "level": 1000, "lang": "中文"},
            {"code": "GEN 1023ACW", "title": "Introduction to Cantonese Opera Art and Skills 粵劇藝術及曲藝概論",
             "level": 1000, "lang": "中文"},
            {"code": "GEN 1026ACF", "title": "Musical Culture of Hong Kong I: Chinese Music 香港音樂文化 (一)：中國音樂",
             "level": 1000, "lang": "中文"},
            {"code": "GEN 1027ACF",
             "title": "Musical Culture of Hong Kong II: Film Music and Popular Music 香港音樂文化(二)：電影音樂、流行音樂",
             "level": 1000, "lang": "中文"},
            {"code": "GEN 2009AEF", "title": "Music in Popular Media ", "level": 2000, "lang": "English"},
            {"code": "GEN 2018ACF", "title": "Chinese Song Lyric Writing 中文歌詞創作", "level": 2000, "lang": "中文"},
            {"code": "GEN 1014AEF", "title": "Psychology of Intimate Relationships ", "level": 1000, "lang": "English"},
            {"code": "GEN 1015AEF", "title": "Understanding World Politics Through Photojournalism ", "level": 1000,
             "lang": "English"},
            {"code": "GEN 2013AEF", "title": "Cultures and Strategies of Games of Chance", "level": 2000,
             "lang": "English"},
            {"code": "GEN 2016AEF", "title": "Myths of the Property Market in Hong Kong", "level": 2000,
             "lang": "English"},
            {"code": "GEN 1017AEF", "title": "Psychology of Work and Internship Preparation", "level": 1000,
             "lang": "English"},
            {"code": "GEN 1018ACF", "title": "Chinese Literature and Culture 中國文學與文化", "level": 1000,
             "lang": "中文"},
            {"code": "GEN 1019ACF",
             "title": "Traveling and Writing of Classical Chinese Literati 中國古代文人的旅遊與寫作", "level": 1000,
             "lang": "中文"},
            {"code": "GEN 1021AEF", "title": "A Journey to Master Your Life Through Interdisciplinary Navigation",
             "level": 1000, "lang": "English"},
            {"code": "GEN 1028ACF", "title": "Science Fiction Writing 科幻小說創作實踐", "level": 1000, "lang": "中文"},
            {"code": "GEN 1029ACF",
             "title": "Fieldwork on Intangible Cultural Heritage in Hong Kong 香港非物質文化遺產的實地考察",
             "level": 1000, "lang": "中文"},
            {"code": "GEN 2011ACF", "title": "Culture and Everyday Life in Ancient China 古代中國文化與日常生活",
             "level": 2000, "lang": "中文"},
            {"code": "GEN 2012ACF", "title": "What Did the Ancient Chinese Think? 中國古人想什麼?", "level": 2000,
             "lang": "中文"},
            {"code": "GEN 2014ABF", "title": "Death and Dying: the Personal and the Social 生命的衰與亡：個人與社會視野",
             "level": 2000, "lang": "Bilingual"},
            {"code": "GEN 2015ACF", "title": "Foodways, Local Society and Globalization 飲食方式、在地社會與全球化",
             "level": 2000, "lang": "中文"},
            {"code": "GEN 2017AEF", "title": "Film Festivals, Exhibition, and Curation", "level": 2000,
             "lang": "English"},
        ],
        "business": [
            {"code": "GEN 2068BEF", "title": "How to Start Your Business", "level": 2000, "lang": "English"},
            {"code": "GEN 2034BCF", "title": "Unleashing Innovation in Business 無限創意在商界", "level": 2000,
             "lang": "中文"},
            {"code": "GEN 1066BCF", "title": "Flip the KOL Classroom 翻轉KOL 教室", "level": 1000, "lang": "中文"},
            {"code": "GEN 1067BCF", "title": "Investment Fundamentals 基礎投資知識", "level": 1000, "lang": "中文"},
            {"code": "GEN 1088BEF", "title": "Stock Investing Made Easy", "level": 1000, "lang": "English"},
            {"code": "GEN 2001BCF",
             "title": "Cultural Heritage and Tourism: Practising the Fundamentals 文化遺產與旅遊：理論實務初探",
             "level": 2000, "lang": "中文"},
            {"code": "GEN 2033BCF", "title": "Gastronomy and Business 美食中尋商機", "level": 2000, "lang": "中文"},
            {"code": "GEN 2035BCF", "title": "Surviving in a Cross-Cultural Workplace 跨文化工作間求生錦囊",
             "level": 2000, "lang": "中文"},
            {"code": "GEN 1068BEF", "title": "You Have a Choice: Career Decision-Making", "level": 1000,
             "lang": "English"},
            {"code": "GEN 2088BCF", "title": "Startup Bootcamp 創業特訓班", "level": 2000, "lang": "中文"},
            {"code": "GEN 1064BEF", "title": "Social Media and Content Marketing", "level": 1000, "lang": "English"},
            {"code": "GEN 1078BEF", "title": "Cultivating Employee Wellness in the Workplace", "level": 1000,
             "lang": "English"},
            {"code": "GEN 2078BCF", "title": "E-Sports: Game-Changing Business 電競：玩•轉商業", "level": 2000,
             "lang": "中文"},
        ],
        "education": [
            {"code": "GEN 1042ECF", "title": "Chinese: From Language to Culture 趣味語文與妙趣文化", "level": 1000,
             "lang": "中文"},
            {"code": "GEN 1043ECF", "title": "Investigating Lyrics of Hong Kong Popular Songs 香港流行歌詞探究",
             "level": 1000, "lang": "中文"},
            {"code": "GEN 2255ECF", "title": "Comprehensive Preparation for PSC 普通話水平測試備考精研", "level": 2000,
             "lang": "中文"},
            {"code": "GEN 1144ECF", "title": "Enhancing Creativity Through Drama 透過戲劇提升創意", "level": 1000,
             "lang": "中文"},
            {"code": "GEN 2045ECF", "title": "Smart Learning and Teaching with AI 智慧學習與教學", "level": 2000,
             "lang": "中文"},
            {"code": "GEN 2045EEF", "title": "Smart Learning and Teaching with AI", "level": 2000, "lang": "English"},
            {"code": "GEN 2043EEF", "title": "Creativity in Everyday English", "level": 2000, "lang": "English"},
            {"code": "GEN 2205EEF", "title": "Essential Skills for IELTS", "level": 2000, "lang": "English"},
            {"code": "GEN 2042EEF", "title": "Society and Interpersonal Relationships", "level": 2000,
             "lang": "English"},
            {"code": "GEN 1041EEF", "title": "Stress and Well-Being", "level": 1000, "lang": "English"},
            {"code": "GEN 2044EBF", "title": "Developing Media Literacy 媒體素養的建立", "level": 2000,
             "lang": "Bilingual"},
            {"code": "GEN 1050EBF", "title": "Japanese Language and Pop Culture 日本語與流行文化", "level": 1000,
             "lang": "Bilingual"},
            {"code": "GEN 1060EBF", "title": "Francaise Fantaisie: Exploring French Language and Culture",
             "level": 1000, "lang": "English"},
            {"code": "GEN 1070EBF", "title": "Korean Language and Culture in the Global Era 全球化時代的韓語與文化",
             "level": 1000, "lang": "Bilingual"},
            {"code": "GEN 1080EBF", "title": "Hallyu: Language, K-Pop and Culture 韓流: 語言、流行音樂與文化",
             "level": 1000, "lang": "Bilingual"},
            {"code": "GEN 1110EBF",
             "title": "Speak and Connect: a Trilingual Approach to Success 演說・連繫：三語之道，成功之路", "level": 1000,
             "lang": "Bilingual"},
            {"code": "GEN 2245ECF", "title": "Dramatic Tension 戲劇的張力", "level": 2000, "lang": "中文"},
        ],
        "nursing": [
            {"code": "GEN 1502NCF", "title": "Strive to Be Healthy 向健康出發", "level": 1000, "lang": "中文"},
            {"code": "GEN 1508NEF", "title": "Pandemics and Humans", "level": 1000, "lang": "English"},
            {"code": "GEN 2504NEF",
             "title": "Unravelling the Cancer Odyssey From Bench to Bedside: an Introduction to Translational Oncology",
             "level": 2000, "lang": "English"},
            {"code": "GEN 2503NEF", "title": "AI Superpowers for Health Heroes", "level": 2000, "lang": "English"},
            {"code": "GEN 1503NEF", "title": "Food for Shape", "level": 1000, "lang": "English"},
            {"code": "GEN 1501NEF", "title": "Positive Education and Mental Health", "level": 1000, "lang": "English"},
            {"code": "GEN 1507NCF", "title": "Healing Key From Herbs (Chinese Medicines Series) 大自然的藥匙(中藥篇)",
             "level": 1000, "lang": "中文"},
            {"code": "GEN 1509NEF", "title": "Challenges in \"Changing\" Global Health", "level": 1000,
             "lang": "English"},
            {"code": "GEN 1504NEF", "title": "Rock, Paper, Scissors: Path to Mental Wellbeing", "level": 1000,
             "lang": "English"},
            {"code": "GEN 2502NEF", "title": "Mindfulness and Wellbeing in Global Society", "level": 2000,
             "lang": "English"},
        ],
        "science": [
            {"code": "GEN 1100SEW", "title": "Introduction to Digital Technologies and Tools", "level": 1000,
             "lang": "English"},
            {"code": "GEN 1110SEW", "title": "AI in Action: Practical Applications Across Fields", "level": 1000,
             "lang": "English"},
            {"code": "GEN 1009SEF", "title": "Environment and Health 環境與健康", "level": 1000, "lang": "English"},
            {"code": "GEN 2013SEF",
             "title": "Nature Conservation: Exploring Biodiversity and Natural Landscapes of Hong Kong", "level": 2000,
             "lang": "English"},
            {"code": "GEN 2037SEF", "title": "Environmental Control and Management", "level": 2000, "lang": "English"},
            {"code": "GEN 1510NCF", "title": "Exercise and Health 運動與健康", "level": 1000, "lang": "中文"},
            {"code": "GEN 2501NEF", "title": "Understanding Health Through Statistics", "level": 2000,
             "lang": "English"},
            {"code": "GEN 2034SEF", "title": "The Scientific Basis of Food and Health", "level": 2000,
             "lang": "English"},
            {"code": "GEN 1500SEF", "title": "Data Visualization for Impressive Presentations", "level": 1000,
             "lang": "English"},
            {"code": "GEN 1000SEF", "title": "Mathematics in Daily Life", "level": 1000, "lang": "English"},
            {"code": "GEN 2001SEF", "title": "Testing and Certification in Daily Life", "level": 2000,
             "lang": "English"},
        ]
    }

    COLLEGE_MAP = {
        "1": ("arts", "School of Arts and Social Sciences"),
        "2": ("business", "Lee Shau Kee School of Business and Administration"),
        "3": ("education", "School of Education and Languages"),
        "4": ("nursing", "School of Nursing and Health Sciences"),
        "5": ("science", "School of Science and Technology")
    }

    def get_user_choices():
        """Collect and validate the user's college, preferred course level, and language."""
        print("\n--- Step 1: Select Your Own College / School ---")
        for num, info in COLLEGE_MAP.items():
            print(num + ". " + info[1] + " (" + info[0] + ")")

        while True:
            college_choice = input("Enter your college number (1-5): ").strip()
            if college_choice in COLLEGE_MAP:
                user_college_key = COLLEGE_MAP[college_choice][0]
                user_college_name = COLLEGE_MAP[college_choice][1]
                break
            else:
                print("ERROR: Invalid selection. Please enter a number from 1 to 5.")

        print("\n--- Step 2: Select Preferred Course Level ---")
        print("1. Level 1000")
        print("2. Level 2000")
        print("3. All Levels")
        while True:
            level_choice = input("Enter your choice (1-3): ").strip()
            if level_choice == "1":
                preferred_level = 1000
                break
            elif level_choice == "2":
                preferred_level = 2000
                break
            elif level_choice == "3":
                preferred_level = 0
                break
            else:
                print("ERROR: Please enter 1, 2, or 3.")

        print("\n--- Step 3: Select Preferred Teaching Language ---")
        print("1. English")
        print("2. 中文 (Chinese)")
        print("3. Bilingual")
        print("4. All Languages")
        while True:
            lang_choice = input("Enter your choice (1-4): ").strip()
            if lang_choice == "1":
                preferred_lang = "English"
                break
            elif lang_choice == "2":
                preferred_lang = "中文"
                break
            elif lang_choice == "3":
                preferred_lang = "Bilingual"
                break
            elif lang_choice == "4":
                preferred_lang = "ALL"
                break
            else:
                print("ERROR: Please enter 1, 2, 3, or 4.")

        return user_college_key, user_college_name, preferred_level, preferred_lang

    def gen_course_intelligent_recommendation(user_college_key, user_college_name, preferred_level, preferred_lang):
        """Recommend eligible GEN courses excluding the user's own college."""
        recommended_list = []

        print("\n=====================================================================")
        print("Your College:", user_college_name)
        print("Rule Applied: Courses from '" + user_college_key + "' are excluded.")
        print("=====================================================================")

        for college_key, courses in GEN_COURSES.items():
            if college_key != user_college_key:
                matched_in_college = []

                for course in courses:
                    level_match = (preferred_level == 0) or (course["level"] == preferred_level)
                    lang_match = (preferred_lang == "ALL") or (course["lang"] == preferred_lang)

                    if level_match and lang_match:
                        course_str = (
                                course["code"] + " | " + course["title"].strip()
                                + " [Level " + str(course["level"]) + ", " + course["lang"] + "]"
                        )
                        matched_in_college.append(course_str)
                        recommended_list.append("[" + college_key.upper() + "] " + course_str)

                if len(matched_in_college) > 0:
                    print("\n>>> Eligible Courses from [" + college_key.upper() + "]:")
                    for item in matched_in_college:
                        print("  - " + item)

        print("\n---------------------------------------------------------------------")
        print("Total Eligible GEN Courses Found:", len(recommended_list))

        if len(recommended_list) > 0:
            pick_index = random.randint(0, len(recommended_list) - 1)
            print("★ Top Intelligent Pick for You:", recommended_list[pick_index])
        else:
            print("No GEN courses matched your selected level and language filters.")
        print("---------------------------------------------------------------------")

        return recommended_list

    def save_recommendations_to_file(filename, user_college_name, recommended_list):
        """Write recommended GEN courses to a text file."""
        fout = open(filename, 'w', encoding='utf-8')
        fout.write("HKMU GEN Course Intelligent Recommendation Report\n")
        fout.write("Student College: " + user_college_name + "\n")
        fout.write("=====================================================================\n")
        for course_entry in recommended_list:
            fout.write(course_entry + "\n")
        fout.close()
        print("Successfully saved", len(recommended_list), "courses to", filename)

    def main():
        "Main menu loop to run the GEN course recommendation program."
        while True:
            print("\n=== GEN Course Intelligent Recommendation System ===")
            print("1. Recommend GEN Courses")
            print("2. Exit")

            try:
                option = int(input("Select an option (1 or 2): "))
            except ValueError:
                print("ERROR: Invalid input. Please enter an integer (1 or 2).")
                continue

            if option == 1:
                college_key, college_name, level, lang = get_user_choices()
                results = gen_course_intelligent_recommendation(college_key, college_name, level, lang)

                if len(results) > 0:
                    save_opt = input("\nSave these recommendations to a text file? (y/n): ").strip().lower()
                    if save_opt == 'y':
                        save_recommendations_to_file("gen_recommendations.txt", college_name, results)
            elif option == 2:
                print("Program ends...")
                break
            else:
                print("ERROR: Please select option 1 or 2.")

    main()

# 5 Andy
def overview_function():
    while True:
        clear_screen()

        total_courses = len(my_courses)
        total_credits = 0
        term_credits = {}
        term_counts = {}
        status_counts = {}

        for course in my_courses:
            cred = course["credit"]
            total_credits = total_credits + cred

            term = course["term"]
            if term == "":
                term = "Unknown"
            if term not in term_credits:
                term_credits[term] = 0
                term_counts[term] = 0
            term_credits[term] = term_credits[term] + cred
            term_counts[term] = term_counts[term] + 1

            status = course["status"]
            if status == "":
                status = "Unknown"
            if status not in status_counts:
                status_counts[status] = 0
            status_counts[status] += 1
            status_counts[status] = status_counts[status] + 1

        print("=========================================================")
        print("              ==PERSONAL DATA OVERVIEW==                 ")
        print("=========================================================")
        print("User Name      : " + current_user)
        print("Total Courses  : " + str(total_courses))
        print("Total Credits  : " + str(total_credits))
        print("---------------------------------------------------------")

        print("[Credits by Term]")
        if total_courses == 0:
            print("No course records yet.")
        else:
            for term in term_credits:
                c_num = term_counts[term]
                c_cred = term_credits[term]
                warning = ""
                if c_cred < 12:
                    warning = " (Below 12 credits)"
                elif c_cred > 18:
                    warning = " (Over 18 credits)"
                print(
                    "  " + term + " : "
                    + str(c_num) + " course(s), "
                    + str(c_cred) + " credits"
                    + warning
                )

        print("---------------------------------------------------------")
        print("[Courses by Status]")
        if total_courses == 0:
            print("No status records yet.")
        else:
            for st in status_counts:
                print("  " + st + " : " + str(status_counts[st]) + " course(s)")

        print("---------------------------------------------------------")
        print("[Selected Courses Summary]")
        if total_courses == 0:
            print("(Empty)")
        else:
            print("Code | Title | Term | Credit | Status")
            print("---------------------------------------------------------")
            for course in my_courses:
                print(
                    course["course_code"] + " | "
                    + course["course_title"] + " | "
                    + course["term"] + " | "
                    + str(course["credit"]) + " | "
                    + course["status"]
                )
        print("=========================================================")
        print()
        print("Export to txt(e)   Quit(q)")
        ch = input("What's next? ")

        if ch == "e":
            export_name = "overview_" + current_user + ".txt"
            f = open(export_name, "w")
            f.write("=========================================================\n")
            f.write("              ==PERSONAL DATA OVERVIEW==                 \n")
            f.write("=========================================================\n")
            f.write("User Name      : " + current_user + "\n")
            f.write("Total Courses  : " + str(total_courses) + "\n")
            f.write("Total Credits  : " + str(total_credits) + "\n")
            f.write("---------------------------------------------------------\n")
            f.write("[Credits by Term]\n")
            for term in term_credits:
                f.write(
                    "  " + term + " : "
                    + str(term_counts[term]) + " course(s), "
                    + str(term_credits[term]) + " credits\n"
                )
            f.write("---------------------------------------------------------\n")
            f.write("[Courses by Status]\n")
            for st in status_counts:
                f.write("  " + st + " : " + str(status_counts[st]) + " course(s)\n")
            f.write("---------------------------------------------------------\n")
            f.write("[Selected Courses Summary]\n")
            for course in my_courses:
                line = (
                    course["course_code"] + " | "
                    + course["course_title"] + " | "
                    + course["term"] + " | "
                    + str(course["credit"]) + " credits | "
                    + course["status"] + "\n"
                )
                f.write(line)
            f.close()
            print("Saved to " + export_name)
            input("Press Enter to continue")
        elif ch == "q":
            return


#Sign up/ Login from Jerry
def login_function():
    global current_user
    load_users()

    while True:
        print("\n--- Login System ---")
        print("1. Create account")
        print("2. Log in")
        print("3. Log out")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            # Ask for a new username and password.
            username = input("Enter a new username: ").strip()
            password = input("Enter a new password: ").strip()

            # Check the details before creating the account.
            if username == "" or password == "":
                print("Username and password cannot be empty.")
            elif "|" in username or "|" in password:
                print("Please do not use |.")
            elif username in users:
                print("This username already exists.")
            else:
                # Keep the new account in memory. It is written to the output file on save.
                users[username] = password
                print("Account created!")

        elif choice == "2":
            if current_user != "":
                print("Please log out first.")
            else:
                username = input("Username: ").strip()
                password = input("Password: ").strip()

                # Check that the username exists and the password matches.
                if username in users and users[username] == password:
                    current_user = username
                    print("Welcome, " + current_user + "!")
                    return current_user
                else:
                    print("Incorrect username or password.")

        elif choice == "3":
            if current_user == "":
                print("You are not logged in.")
            else:
                # Clear the login status without deleting the account.
                current_user = ""
                print("You have logged out.")

        elif choice == "4":
            print("Goodbye!")
            return ""

        else:
            print("Please enter 1, 2, 3, or 4.")
login_function()
clear_screen()
if current_user == "":
    save_input()
    sys.exit()


#Some Set up
read_input(input_path)
mine = []
for course in my_courses:
    if course["username"] == current_user:
        mine.append(course)
my_courses = mine
read_todos(input_path)



# Main interface The program start here
while True:
    print("\n")
    print("       ========Study Information Assistance========       \n")
    print("               Course Information Inquiry(1)\n")
    print("               To-do list(2)\n")
    print("               Timetable(3)\n")
    print("               GEN Subject Suggestion(4)\n")
    print("               Personal Data Overview(5)\n")

    ans = input()
    clear_screen()

    if ans == "1":
        courseinfo_function()
        save_input()
        clear_screen()
    elif ans == "2":
        time_function()
        save_input()
        clear_screen()
    elif ans == "3":
        timetable_function()
        clear_screen()
    elif ans == "4":
        gen_function()
        clear_screen()
    elif ans == "5":
        overview_function()
        clear_screen()
    else:
        save_input()
        sys.exit()
