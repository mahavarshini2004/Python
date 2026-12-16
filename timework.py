class developer:
    def cal_completion_days(self,totalworkunits):
        return totalworkunits / 1.0
class SeniorDeveloper:
    def cal_completion_days(self,totalworkunits):
        return totalworkunits / 2.5
class JuniorIntern:
    def cal_completion_days(self,totalworkunits):
        return totalworkunits / 0.5

totalworkunits = 50
dev = developer()
senior = SeniorDeveloper()
junior = JuniorIntern()

print("Developer completion days:",dev.cal_completion_days(totalworkunits))
print("Senior Developer completion days:",senior.cal_completion_days(totalworkunits))
print("Junior developer completion days:",junior.cal_completion_days(totalworkunits))



