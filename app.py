from flask import Flask
app=Flask(_name_)
@app.route("/")
def home():
  return "Hello Students! Python Docker Container executed successfully"
if __name__=="__main__":
  app.run(host="0.0.0.0",port=5000)
