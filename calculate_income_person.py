def Calculate(monthly_income, tax_rate, monthly_expenses, currency) :
    monthly_tax = monthly_income * (tax_rate / 100)
    monthly_full_income = monthly_income - monthly_tax
    monthly_full_new = monthly_full_income - monthly_expenses
    year_income = monthly_income * 12
    yearly_tax = monthly_tax * 12
    year_full_income = year_income - yearly_tax
    year_expenses = monthly_expenses * 12
    year_full_new = year_full_income - year_expenses

    print("-----------------------------------")
    print(f"Monthly Income : {currency}{monthly_income:,.3f}")
    print(f"Tax Rate : {tax_rate:,.0f}%")
    print(f"Monthly Tax : {currency}{monthly_tax:,.3f}")
    print(f"Monthly Full Income : {currency}{monthly_full_income:,.3f}")
    print(f"Monthly Expenses : {currency}{monthly_expenses:,.3f}")
    print(f"Monthly Full New : {currency}{monthly_full_new:,.3f}")
    print(f"Year Income : {currency}{year_income:,.3f}")
    print(f"Yearly Tax : {currency}{yearly_tax:,.3f}")
    print(f"Yearly Full Income : {currency}{year_full_income:,.3f}")
    print(f"Yearly Expenses : {currency}{year_expenses:,.3f}")
    print(f"Yearly Full New : {currency}{year_full_new:,.3f}")
    print("-----------------------------------")

def main() :
    try :
        monthly_income_input = float(input("Please enter your monthly income : "))
        tax_rate_input = float(input("Please enter your tax rate (%) : "))
        monthly_expenses_input = float(input("Please enter your monthly expenses : "))

        Calculate(monthly_income_input, tax_rate_input, monthly_expenses_input, "Toman")

    except ValueError as e :
        print(f"Error : {e}")

if __name__ == "__main__" :
    main()