from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

employee_project = Table(
    "employee_project", 
    Base.metadata,
    Column("employee_id", Integer, ForeignKey("employees.id"), primary_key=True),
    Column("project_id", Integer, ForeignKey("projects.id"), primary_key=True)
)

class Department(Base):
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    
    employees = relationship("Employee", back_populates="department")


class Employee(Base):
    __tablename__ = "employees"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="employees")
    
    device = relationship("Device", back_populates="employee", uselist=False)
    projects = relationship("Project", secondary=employee_project, back_populates="employees")


class Device(Base):
    __tablename__ = "devices"
    
    id = Column(Integer, primary_key=True, index=True)
    serial_number = Column(String(50), unique=True, nullable=False)
    
    employee_id = Column(Integer, ForeignKey("employees.id"), unique=True)
    employee = relationship("Employee", back_populates="device")


class Project(Base):
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    
    employees = relationship("Employee", secondary=employee_project, back_populates="projects")
    
    
# Lỗi 1 
# Vị trí: device = relationship(...) (Employee) và employee_id = Column(...) (Device)
# Nguyên nhân: Thiếu uselist=False ở ORM khiến employee.device trả về danh sách thay vì 1 đối tượng; thiếu unique=True ở DB khiến 1 nhân viên liên kết được nhiều thiết bị
# Sửa: Thêm uselist=False vào relationship("Device", ...) và thêm unique=True vào employee_id

# Lỗi 2 
# Vị trí: employees = relationship("Employee", back_populates="department_id") (Department)
# Nguyên nhân: back_populates trỏ sai vào tên cột khóa ngoại (department_id) thay vì tên thuộc tính relationship (department)
# Sửa: Đổi back_populates="department_id" thành back_populates="department"

# Lỗi 3
# Vị trí: projects = relationship(...) (Employee) và employees = relationship(...) (Project)
# Nguyên nhân: Thiếu tham số secondary trỏ đến bảng trung gian employee_project
# Sửa: Thêm secondary=employee_project vào cả 2 khai báo relationship