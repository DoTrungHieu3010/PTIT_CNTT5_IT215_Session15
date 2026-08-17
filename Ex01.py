from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

student_course = Table(
    "student_course", 
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True)
)

class Department(Base):
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    
    students = relationship("Student", back_populates="department")


class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="students")
    
    profile = relationship("Profile", back_populates="student", uselist=False)
    courses = relationship("Course", secondary=student_course, back_populates="students")


class Profile(Base):
    __tablename__ = "profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255))
    
    student_id = Column(Integer, ForeignKey("students.id"), unique=True)
    student = relationship("Student", back_populates="profile")


class Course(Base):
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    
    students = relationship("Student", secondary=student_course, back_populates="courses")
    
    
# Lỗi 1 
# Tên lỗi: Sai kiểu dữ liệu quan hệ ở ORM và thiếu ràng buộc ở DB
# Vị trí gây lỗi: profile = relationship("Profile", back_populates="student") trong Student và student_id = Column(Integer, ForeignKey("students.id")) trong Profile
# Nguyên nhân: Mặc định SQLAlchemy hiểu relationship là 1-N nên student.profile sẽ trả về danh sách thay vì một đối tượng. Ở DB, cột student_id thiếu unique=True nên vẫn cho phép tạo nhiều Profile trỏ về cùng 1 Student
# Cách khắc phục: Thêm uselist=False vào relationship("Profile", ...) trong class Student và thêm unique=True vào student_id trong class Profile

# Lỗi 2 
# Tên lỗi: Lỗi sai tên thuộc tính đồng bộ ngược 
# Vị trí gây lỗi: students = relationship("Student", back_populates="department_id") trong Department
# Nguyên nhân: back_populates phải trỏ tới tên thuộc tính relationship đối ứng (department), nhưng code lại trỏ tới tên cột khóa ngoại (department_id)
# Cách khắc phục: Sửa back_populates="department_id" thành back_populates="department"

# Lỗi 3 
# Tên lỗi: Thiếu khai báo bảng trung gian
# Vị trí gây lỗi: courses = relationship("Course", back_populates="students") trong Student và students = relationship("Student", back_populates="courses") trong Course
# Nguyên nhân: Quan hệ N-N trong SQLAlchemy ORM bắt buộc phải khai báo tham số secondary để trỏ đến bảng liên kết student_course
# Cách khắc phục: Thêm secondary=student_course vào khai báo relationship ở cả hai class Student và Course
    
    
    
