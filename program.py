try:
    file = open("invoice.txt", "r")
    invoice_no = int(file.read())
    file.close()

except:
    invoice_no = 0

invoice_no = invoice_no + 1

file = open("invoice.txt", "w")
file.write(str(invoice_no))
file.close()

print("\n")
search = input("Do you want to search an invoice? (yes/no): ")

if search.lower() == "yes":
    find_no = input("Enter Invoice Number: ")

    try:
        file = open("backup.txt", "r")
        lines = file.readlines()
        file.close()

        found = False
        invoice_data = []

        for line in lines:
            if "Invoice No :" in line:
                if invoice_data:
                    if found:
                        break
                    invoice_data = []

                if find_no == line.split(":")[1].strip():
                    found = True

            if found:
                invoice_data.append(line)

        if found:
            print("\nInvoice Found\n")
            print("".join(invoice_data))
        else:
            print("Invoice Number not found!")

    except:
        print("backup.txt file not found!")

user_id=input("Enter your id :")
user_password=input("Enter password :")
if user_id != "g@1" or user_password != "123":
    print("Invalide user or password")
    print("Try again!!!")

else:
    print("Welcome, Gautam raj gupta")
    print("\n")
    frm=input("From :")
    too=input("To :")
    cons=input("consignee :")
    consi=input("consigneer :")
    cho=input("payment mode Due, To pay ,Paid:")
            
    dis=input("Description :")
    pkg=int(input("Pkg :"))
    rt=float(input("Rate :"))
    choo=input("Pkg, Kg, Fixed :")
if choo == "pkg" :
               amount = pkg*rt
               vat=(amount*13)/100
               total=amount+vat
elif choo == "kg" :
                kg=float(input("Enter the kg : "))
                amount = kg*rt
                vat=(amount*13)/100
                total=amount+vat
elif choo == "fix":
                amount = rt
                vat =(amount*13)/100
                total=amount+vat
else :
                print("Invalide!!!")


print("\n\n\n")

print("-------------------Xyz company-----------------")
print("\t\t   Tax invoice")
print("-----------------------------------------------")
print("Invoice No : " ,str(invoice_no))
print("-----------------------------------------------")
print("from : ",frm.upper(),"\t\tto :",too.upper())
#print("From :",frm.upper())
#print("To :",too.upper())
print("-----------------------------------------------")
print("consignee :",cons.upper())
print("consigneer :",consi.upper(),)
if cho!="to pay":
    print("Costumer :",cons.upper(),"\tMode :",cho.upper())
else :
    print("costumer :",consi.upper(),"\tMode :",cho.upper())
#print("Payment mode :",cho.upper())
print("-----------------------------------------------")
print("Discription :",dis.upper())
print("no.of pakage :",pkg)
if choo!="kg":
    print(choo.upper())
else :
    print(choo.upper()," : ",kg)
print("Rate :",rt)
print("\t\t\ttaxable amount :",amount)
print("-----------------------------------------------")
print("\t\t\t\tVat13% =",vat)
print("\t\t\t\tTotal =",total)
print("-----------------------------------------------")

print("\n\n\n")
print("-------------------Xyz company-----------------")
print("\t\t\tInvoice")
print("Invoice No : " ,str(invoice_no))
print("From :",frm.upper())
print("To :",too.upper())
print("consignee :",cons.upper())
print("consigneer :",consi.upper())
print("Payment mode :",cho.upper())
if cho!="to pay":
    print("Costumer :",cons.upper())
else :
    print("costumer :",consi.upper())
print("Discription :",dis.upper())
print("no.of pakage :",pkg)
if choo!="kg":
    print(choo.upper())
else :
    print(choo.upper()," : ",kg)
print("Rate :",rt)
print("taxable amount :",amount)
print("Vat 13% =",vat)
print("Total =",total)
print("\n\n\n")

file = open("backup.txt","a")

file.write("-------------------Xyz company-----------------\n")
file.write("\t\tInvoice copy 1\n")
file.write("Invoice No : " + str(invoice_no) + "\n")
file.write("From : " + frm + "\n")
file.write("To : " + too + "\n")
file.write("consignee : " + cons + "\n")
file.write("consigneer : " + consi + "\n")
file.write("Payment mode : " + cho + "\n")

if cho != "to pay":
    file.write("Customer : " + cons + "\n")
else:
    file.write("Customer : " + consi + "\n")

file.write("Description : " + dis + "\n")
file.write("no.of package : " + str(pkg) + "\n")

if choo != "kg":
    file.write(choo.upper() + "\n")
else:
    file.write(choo.upper() + " : " + str(kg) + "\n")

file.write("Rate : " + str(rt) + "\n")
file.write("taxable amount : " + str(amount) + "\n")
file.write("Vat 13% = " + str(vat) + "\n")
file.write("Total = " + str(total) + "\n\n")

file.close()

print("backup successful")


