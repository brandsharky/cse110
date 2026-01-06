# Brandon Arroyo
# 10/08/2025



with open("hr_system.txt") as hr_file:
  next(hr_file)

  for line in hr_file:
    clean_line = line.strip()

    data = clean_line.split(" ")

    name = data[0]
    emp_ID = int(data[1])
    title = data[2]
    salary = float(data[3])

    # print(f"{name} (ID: {emp_ID}), {title} - ${salary:.2f}")

    # Divide the salary into bimonthly paychecks
    paycheck = salary / 24

    # Give bonus to engineers
    if title.lower() == "engineer":
      paycheck += 1000

    # print updated results
    print(f"{name} (ID: {emp_ID}), {title} - ${paycheck:.2f}")


