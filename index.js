const express = require("express");
const app = express();

app.use("/", (req,res,next)=>{
  res.send("this is express server")
})
app.get("/", (req, res,next) => {
  res.send("Hello World");
});

app.listen(3000, () => {
  console.log("Server running on port 3000");
});
