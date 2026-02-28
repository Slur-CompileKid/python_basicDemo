class Salary{
    public static void main(String[] args) {
        
        double dailyAllowance= 1700;
        double dailySalary=1417.50;

        double weeklyAllowance= dailyAllowance*5;
        double weeklySalary= dailySalary*5;

        double monthlyAllowance= weeklyAllowance*4;
        double monthlySalary= weeklySalary*4;

        double totalMonthlySalary= monthlyAllowance+ monthlySalary;

        System.out.println("Total Monthly Salary: " + totalMonthlySalary);




    }
}