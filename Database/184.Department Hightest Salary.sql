SELECT d.name AS "Department",e.name AS "Employee",e.salary AS "Salary" 
FROM 
Department d JOIN Employee e 
ON e.departmentId=d.id 
where e.salary=(
    select MAX(e2.salary) 
    from Employee e2 
    where e2.departmentId=e.departmentId)
