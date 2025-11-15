m_reason = input("Do you have a medical reason?(Yes/No): ")
if m_reason.lower() == "yes":
    print("YOu can enter the exam")

else:
        atendence = int(input("Please enter your atendence(%): "))
        if atendence >= 75:
            print("You can enter the exam")
        else:
            print("You cannot enter the exam")