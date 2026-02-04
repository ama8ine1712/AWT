
const express =  require('express')
const app = express()
const port = 3089

app.use(express.static(__dirname+"/html"));

app.get('/',(req,res)=>{
    res.sendFile(__dirname+'/html/about.html')
})

app.listen(port,()=>{

})