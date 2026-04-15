class AttendanceTracker:
    def __init__(self, detention_percentage):
        self.students = []
        self.subjects = []
        self.attendance = {}
        self.detention_percentage = detention_percentage

    def record_attendance(self, attendance_record):
        student_name, subjects, total_lectures_per_subject, attendance_per_subject = attendance_record
        if student_name not in self.students:
            self.students.append(student_name)
            self.attendance[student_name] = {}
        for subject, total_lectures, attendance in zip(subjects, total_lectures_per_subject, attendance_per_subject):
            if subject not in self.subjects:
                self.subjects.append(subject)
            self.attendance[student_name][subject] = {'total_lectures': total_lectures, 'attendance': attendance}

    def calculate_total_percentage(self, student):
        total_attended_all = sum(self.attendance[student][subject]['attendance'].count(1) for subject in self.subjects)
        total_lectures_all = sum(self.attendance[student][subject]['total_lectures'] for subject in self.subjects)
        total_percentage = (total_attended_all / total_lectures_all) * 100 if total_lectures_all != 0 else 0
        return total_percentage

    def send_notifications(self, detained_students):
        if detained_students:
            print("\nDetained Students:")
            for student in detained_students:
                print(student)
            send_alert = input("\nDo you want to send alerts to detained students? (yes/no): ").lower()
            if send_alert == 'yes':
                print("\nNote: Alert sent to all detained students")
            else:
                print("\nNote: Alert not sent to detained students")
        else:
            print("\nNo students are detained.")

tracker = AttendanceTracker(0) 

# Accept total number of lectures for each subject
num_subjects = int(input("Enter the number of subjects: "))
subjects = []
total_lectures_per_subject = []
for i in range(num_subjects):
    subject_name = input(f"Enter the name of subject {i+1}: ")
    total_lectures = int(input(f"Enter the total number of lectures for {subject_name}: "))
    subjects.append(subject_name)
    total_lectures_per_subject.append(total_lectures)

# Accept attendance input for each student for all subjects
num_students = int(input("Enter the number of students: "))
for _ in range(num_students):
    student_name = input("Enter student name: ")
    attendance_per_subject = []
    for subject in subjects:
        present_count = int(input(f"Enter the number of lectures {student_name} was present for in {subject}: "))
        total_lectures_attendance = [1] * present_count + [0] * (total_lectures_per_subject[subjects.index(subject)] - present_count)
        attendance_per_subject.append(total_lectures_attendance)
    attendance_record = (student_name, subjects, total_lectures_per_subject, attendance_per_subject)
    tracker.record_attendance(attendance_record)

# Accept detention threshold from user
detention_threshold = float(input("Enter the detention threshold percentage: "))
tracker.detention_percentage = detention_threshold

# Calculate and print attendance statistics for each student
print("\nAttendance Statistics:")
print("Student", end='\t')
for subject in subjects:
    print(f"{subject} (Attended)", end='\t')
    print(f"{subject} (Total)", end='\t')
    print(f"{subject} (%)", end='\t')
print("Total (%)", end='\t')
print()
for student in tracker.students:
    print(student, end='\t')
    for subject in subjects:
        total_lectures = tracker.attendance[student][subject]['total_lectures']
        attended_lectures = tracker.attendance[student][subject]['attendance'].count(1)
        attendance_percentage = (attended_lectures / total_lectures) * 100 if total_lectures != 0 else 0
        print(f"{attended_lectures}", end='\t')
        print(f"{total_lectures}", end='\t')
        print(f"{attendance_percentage:.2f}", end='\t')
    total_percentage = tracker.calculate_total_percentage(student)
    print(f"{total_percentage:.2f}", end='\t')
    print()

# Determine detained students and ask for alert
detained_students = [student for student in tracker.students if tracker.calculate_total_percentage(student) < tracker.detention_percentage]
tracker.send_notifications(detained_students)