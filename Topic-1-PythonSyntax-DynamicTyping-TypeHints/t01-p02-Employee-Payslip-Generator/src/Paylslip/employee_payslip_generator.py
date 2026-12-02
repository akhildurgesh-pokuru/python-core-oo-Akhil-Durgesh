name = input("Enter the name of the employee: ")
basic = int(input("Enter the basic of the employee: "))
hra_per = int(input("Enter the hra percentage of the employee: "))
pf_per = int(input("Enter the pf percentage: "))

def calculate_payslip(name, basic, hra_per, pf_per):

    hra = (basic*hra_per)/100
    gross = basic + hra

    pf = (basic*pf_per)/100

    netpay = gross - pf

    print("Employee Name: ",name)
    print("Gross: ",gross)
    print("PF: ",pf)
    print("Netpay: ",netpay)

calculate_payslip(name, basic, hra_per, pf_per)