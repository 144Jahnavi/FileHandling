

def read_marks(marks):
    data = {}
    try:
        with open(marks, 'r') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    sid, name, subject, marks = line.split(',')
                    marks = int(marks)
                except ValueError:
                    print(f"Skipping invalid line: {line}")
                    continue

                if sid not in data:
                    data[sid] = {'name': name, 'subjects': {}}
                data[sid]['subjects'][subject] = marks
    except FileNotFoundError:
        print(f"File '{marks}' not found.")
    return data


def generate_report(data):
    report = []
    for sid, info in data.items():
        subjects = info['subjects']
        total = sum(subjects.values())
        avg = total / len(subjects)
        high_sub = max(subjects, key=subjects.get)
        low_sub = min(subjects, key=subjects.get)

        report.append({
            'id': sid,
            'name': info['name'],
            'total': total,
            'avg': avg,
            'high_sub': high_sub,
            'high_marks': subjects[high_sub],
            'low_sub': low_sub,
            'low_marks': subjects[low_sub]
        })

   
    report.sort(key=lambda x: x['avg'], reverse=True)
    return report


def write_summary(report, output_file):
    with open(output_file, 'w') as f:
        for r in report:
            f.write(f"Student ID: {r['id']}\n")
            f.write(f"Name: {r['name']}\n")
            f.write(f"Total Marks: {r['total']}\n")
            f.write(f"Average Marks: {r['avg']:.1f}\n")
            f.write(f"Highest Scored Subject: {r['high_sub']} ({r['high_marks']})\n")
            f.write(f"Lowest Scored Subject: {r['low_sub']} ({r['low_marks']})\n")
            f.write("--------------------------------------\n")


def main():
    data = read_marks('marks.txt')
    if not data:
        print("No valid data found.")
        return
    report = generate_report(data)
    write_summary(report, 'report.txt')
    print("Report generated successfully in 'report.txt'.")


if __name__ == "__main__":
    main()
