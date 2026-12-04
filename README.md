
1. 가상환경 생성 및 패키지 설치 

```
python -m venv .venv
#가상환경모드
#window : .venv/Scripts/activate #비활성화는 deactivate
#mac : source .venv/bin/activate 
pip install -r requirements.txt
```
2. 서버 실행
```
uvicorn app.main:app --reload
```
