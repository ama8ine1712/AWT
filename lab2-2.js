
const express = require('express');
const app = express();
const port = 3089;

app.use(express.static('html'));

app.get('/', (req, res) => {
    res.sendFile(__dirname + '/html/post.html');
});

app.get('/about', (req, res) => {
    res.sendFile(__dirname + '/html/about.html');
});

app.listen(port, () => {
    console.log(`Server running on port ${port}`);
});
