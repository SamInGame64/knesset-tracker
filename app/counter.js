// Counts visits without cookies or anything stored on the visitor's device. Shared by the site and the admin page.
// COUNTER is the GoatCounter site name (the part before .goatcounter.com). While it is empty, nothing is counted.
const COUNTER='knessettracker';
const hit=(()=>{let first=true;return(path,title,event)=>{try{
  if(!COUNTER||!/^(www\.)?knessettracker\.com$/.test(location.hostname)||navigator.webdriver||localStorage.getItem('skipgc')=='t')return;
  const send=(p,t,ev,r)=>{const q=new URLSearchParams({p,t,s:screen.width,rnd:Math.random().toString(36).slice(2,7)});if(ev)q.set('e','true');if(r)q.set('r',r);navigator.sendBeacon(`https://${COUNTER}.goatcounter.com/count?`+q)};
  if(first){first=false;send('visit','Visit',true,document.referrer)}
  send(event?path:'/'+path,title,event);
}catch{}}})();
