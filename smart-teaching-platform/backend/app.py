from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

# 模拟数据库
users = {
    "teacher1": {"password": "123", "role": "teacher", "name": "张老师"},
    "student1": {"password": "123", "role": "student", "name": "李明"},
}

courses = [
    {"id": 1, "title": "Python编程基础", "teacher": "张老师", "students": ["李明", "王芳"], "lessons": 12},
    {"id": 2, "title": "数据结构与算法", "teacher": "李老师", "students": ["李明"], "lessons": 16},
]

assignments = [
    {"id": 1, "course_id": 1, "title": "第一章练习", "deadline": "2024-09-01", "submissions": []},
]

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    if username in users and users[username]['password'] == password:
        return jsonify({
            'success': True,
            'user': {'username': username, **users[username]}
        })
    return jsonify({'success': False, 'message': '用户名或密码错误'}), 401

@app.route('/api/courses', methods=['GET'])
def get_courses():
    return jsonify(courses)

@app.route('/api/assignments', methods=['GET'])
def get_assignments():
    return jsonify(assignments)

@app.route('/api/submit_assignment', methods=['POST'])
def submit_assignment():
    data = request.json
    assignment_id = data.get('assignment_id')
    student = data.get('student')
    content = data.get('content')
    
    for assignment in assignments:
        if assignment['id'] == assignment_id:
            submission = {
                'student': student,
                'content': content,
                'submit_time': datetime.now().isoformat(),
                'grade': None
            }
            assignment['submissions'].append(submission)
            return jsonify({'success': True, 'message': '提交成功'})
    
    return jsonify({'success': False, 'message': '作业不存在'}), 404

@app.route('/api/grade_assignment', methods=['POST'])
def grade_assignment():
    data = request.json
    assignment_id = data.get('assignment_id')
    student = data.get('student')
    grade = data.get('grade')
    
    for assignment in assignments:
        if assignment['id'] == assignment_id:
            for submission in assignment['submissions']:
                if submission['student'] == student:
                    submission['grade'] = grade
                    return jsonify({'success': True, 'message': '评分成功'})
    
    return jsonify({'success': False, 'message': '未找到提交记录'}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)
