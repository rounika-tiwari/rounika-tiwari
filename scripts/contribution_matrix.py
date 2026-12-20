import os,json,urllib.request,datetime
query='''query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}}}'''
req=urllib.request.Request("https://api.github.com/graphql",data=json.dumps({"query":query,"variables":{"login":"rounika-tiwari"}}).encode(),headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],"Content-Type":"application/json"})
with urllib.request.urlopen(req) as r: data=json.load(r)
if "errors" in data: raise RuntimeError(data["errors"])
cal=data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks=cal["weeks"]
colors={"NONE":"#251b3b","FIRST_QUARTILE":"#57318a","SECOND_QUARTILE":"#8654c7","THIRD_QUARTILE":"#c084fc","FOURTH_QUARTILE":"#67e8f9"}
w=56+len(weeks)*14
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 174" width="{w}" height="174" role="img" aria-label="GitHub contribution calendar">',
f'<rect x="1" y="1" width="{w-2}" height="172" rx="14" fill="#110c20" stroke="#7653a4"/>',
'<text x="20" y="27" fill="#e9d5ff" font-family="monospace" font-size="15">CONTRIBUTION MATRIX</text>',
f'<text x="20" y="46" fill="#67e8f9" font-family="monospace" font-size="11">{cal["totalContributions"]} contributions in the last year</text>']
for i,week in enumerate(weeks):
 for j,day in enumerate(week["contributionDays"]):
  x=20+i*14;y=58+j*12;c=colors.get(day["contributionLevel"],"#251b3b")
  anim=''
  if day["contributionCount"]>0 and (i+j)%4==0:
   anim=f'<animate attributeName="opacity" values="1;0.55;1" dur="{2.5+(i%5)*0.4}s" begin="{(i%7)*0.3}s" repeatCount="indefinite"/>'
  s.append(f'<rect x="{x}" y="{y}" width="10" height="9" rx="2" fill="{c}"><title>{day["date"]}: {day["contributionCount"]} contributions</title>{anim}</rect>')
s.append('<text x="20" y="155" fill="#c4b5fd" font-family="monospace" font-size="10">Less</text>')
for i,c in enumerate(colors.values()): s.append(f'<rect x="{52+i*13}" y="146" width="9" height="9" rx="2" fill="{c}"/>')
s.append('<text x="120" y="155" fill="#c4b5fd" font-family="monospace" font-size="10">More</text></svg>')
open("assets/contribution-matrix.svg","w").write("".join(s))
