style = """
<style>
[data-testid="stDialog"] > div {
    padding: 2rem;
}

[data-testid="stDialog"] h1 {
    text-align: center;
}
[data-testid="stDialog"] {
    backdrop-filter: blur(15px);
}

[data-testid="stDialog"] > div > div{
    border-radius: 4px;
    width : 100%;
    height : 100%;
    background : transparent;
    position : relative;
    z-index : 40;
    display : flex;
    flex-direction : column;
    justify-content : center;
    align-items : center;
}

.voice-wave{
    display:flex;
    justify-content:center;
    align-items:center;
    gap:8px;
    height:120px;
}

.voice-wave span{
    width:4px;
    height:20px;
    border-radius:999px;
    background:red;
    opacity:.4;
}

/* Animate only when speaking */
.voice-wave.speaking span{
    animation:wave 1s infinite ease-in-out;
}

.voice-wave.speaking span:nth-child(1){animation-delay:.0s;}
.voice-wave.speaking span:nth-child(2){animation-delay:.1s;}
.voice-wave.speaking span:nth-child(3){animation-delay:.2s;}
.voice-wave.speaking span:nth-child(4){animation-delay:.3s;}
.voice-wave.speaking span:nth-child(5){animation-delay:.2s;}
.voice-wave.speaking span:nth-child(6){animation-delay:.1s;}
.voice-wave.speaking span:nth-child(7){animation-delay:.0s;}
.voice-wave.speaking span:nth-child(8){animation-delay:.0s;}
.voice-wave.speaking span:nth-child(9){animation-delay:.1s;}
.voice-wave.speaking span:nth-child(10){animation-delay:.2s;}
.voice-wave.speaking span:nth-child(11){animation-delay:.3s;}
.voice-wave.speaking span:nth-child(12){animation-delay:.2s;}
.voice-wave.speaking span:nth-child(13){animation-delay:.1s;}
.voice-wave.speaking span:nth-child(14){animation-delay:.0s;}

@keyframes wave{
    0%,100%{
        height:20px;
        opacity:.4;
    }
    50%{
        height:60px;
        opacity:1;
    }
}
</style>
"""