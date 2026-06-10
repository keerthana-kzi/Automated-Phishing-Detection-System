def generate_report(content):

    with open("../reports/analysis_report.txt", "w") as report:
        report.write(content)

    print("Report saved successfully.")