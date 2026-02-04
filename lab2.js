const express = require("express");
const app = express();
app.get("/",(req,res,next)=>{
    res.send("This is the express server")
})

app.get("/hello",(req,res,next)=>{
    res.send("This is the hello response");
})

app.listen(3003,()=>{
    console.log("server is running");
})