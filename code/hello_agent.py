from datetime import datetime
import os

# output 폴더가 없으면 생성
os.makedirs('output', exist_ok=True)

# 현재 시각 가져오기
current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

# output/hello.txt에 현재 시각 저장
with open('output/hello.txt', 'w', encoding='utf-8') as f:
    f.write(f'현재 시각: {current_time}\n')

print(f'현재 시각이 output/hello.txt에 저장되었습니다: {current_time}')
