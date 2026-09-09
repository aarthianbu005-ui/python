
applications = []


# Add Job Application
def add_application():

    company = input("Enter Company Name: ")
    role = input("Enter Job Role: ")
    application_date = input("Enter Application Date: ")
    interview_date = input("Enter Interview Date: ")
    status = input("Enter Status (Applied/Interview/Selected/Rejected): ")

    application = {
        "company": company,
        "role": role,
        "application_date": application_date,
        "interview_date": interview_date,
        "status": status
    }

    applications.append(application)

    print("Application Added Successfully!")


# View Applications
def view_applications():

    if len(applications) == 0:
        print("No Applications Found.")

    else:

        for i, app in enumerate(applications):

            print("\nApplication ID:", i + 1)
            print("Company:", app["company"])
            print("Job Role:", app["role"])
            print("Application Date:", app["application_date"])
            print("Interview Date:", app["interview_date"])
            print("Status:", app["status"])


# Search Application
def search_application():

    company = input("Enter Company Name to Search: ")

    found = False

    for app in applications:

        if app["company"].lower() == company.lower():

            print("\nApplication Found!")
            print("Company:", app["company"])
            print("Job Role:", app["role"])
            print("Status:", app["status"])

            found = True

    if found == False:
        print("Application Not Found.")


# Filter by Status
def filter_status():

    status = input("Enter Status to Filter: ")

    for app in applications:

        if app["status"].lower() == status.lower():

            print("\nCompany:", app["company"])
            print("Job Role:", app["role"])
            print("Status:", app["status"])


# Main Program

while True:

    print("\n===== JOB APPLICATION TRACKER =====")

    print("1. Add Application")
    print("2. View Applications")
    print("3. Search Application")
    print("4. Filter by Status")
    print("5. Exit")

    choice = input("Enter Your Choice: ")


    if choice == "1":

        add_application()


    elif choice == "2":

        view_applications()


    elif choice == "3":

        search_application()


    elif choice == "4":

        filter_status()


    elif choice == "5":

        print("Thank You!")
        break


    else:

        print("Invalid Choice!")



