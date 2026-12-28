"""EduLab Exam Countdown Planner - backwards revision planning."""
from dataclasses import dataclass
from datetime import date, timedelta
import math

@dataclass
class Exam:
    subject:str; exam_date:date; topics:int; done:int=0
    def days_left(self,today): return (self.exam_date-today).days
    @property
    def remaining(self): return max(0,self.topics-self.done)
    def urgency(self,today):
        d=max(1,self.days_left(today))
        return round(self.remaining/d,2)  # topics per day required
    def phase(self,today):
        d=self.days_left(today)
        if d<=1: return "Rest / light revision"
        if d<=7: return "Mock tests + weak spots"
        if d<=21: return "Practice questions"
        return "Learn new topics"

def main():
    today=date.today()
    exams=[Exam("Mathematics",today+timedelta(days=18),24,9),
           Exam("Physics",today+timedelta(days=25),20,6),
           Exam("Chemistry",today+timedelta(days=32),22,11),
           Exam("English",today+timedelta(days=11),12,8),
           Exam("Computer Sci",today+timedelta(days=40),16,4)]
    print(f"EduLab Exam Countdown Planner  (today: {today})\n"+"="*52)
    for e in sorted(exams,key=lambda x:x.days_left(today)):
        per_day=math.ceil(e.urgency(today)*10)/10
        print(f"{e.subject:<14} {e.exam_date}  {e.days_left(today):>3} days | "
              f"{e.done}/{e.topics} topics | {per_day} topics/day | {e.phase(today)}")
    first=min(exams,key=lambda x:x.days_left(today))
    print(f"\nNearest exam: {first.subject} in {first.days_left(today)} days.")
    print(f"Finish syllabus 3 days early: target {first.exam_date-timedelta(days=3)} for final revision buffer.")
    assert all(e.days_left(today)>0 for e in exams)

if __name__=="__main__": main()
