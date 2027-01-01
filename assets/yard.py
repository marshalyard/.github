"""Draws yard.svg, the picture of all components: python3 assets/yard.py

When a component moves on, change its state here and run it again.
"""
import pathlib

RELEASED = {"gatehouse", "goodshed", "logbook", "pointsman", "roundhouse", "signalbox", "stationmaster"}
IN_PROGRESS = set()  # every other one is planned

INK="#172033"; PALE="#e8edf5"; DIM="#9aa7bd"; PANEL="#202b42"; LINE="#34425f"
AMBER="#ffb020"; GREEN="#3ecf8e"; BLUE="#5aa9ff"; ROSE="#ff7d8a"; VIOLET="#b79bff"
o=[]
def add(s): o.append(s)
def text(x,y,s,size,fill=PALE,weight=400,anchor="start"):
    add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>')
W,H=1280,930
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d" font-family="ui-sans-serif, -apple-system, \'Segoe UI\', Helvetica, Arial, sans-serif">')
add('<title id="t">marshalyard: a cloud drawn as a rail yard</title>')
add('<desc id="d">Requests come in through gatehouse, the API gateway, and events through pointsman, the event router. Both lead to roundhouse, which runs functions. goodshed, the registry, holds the code that roundhouse runs. Functions reach the storage sidings: siding for queues, depot for objects, lockers for key-value tables and ledger for SQL. Above the tracks, stationmaster decides who may do what, signalbox is the control plane, and yardmaster and the yard command line are how people use it. logbook keeps the logs. gatehouse, goodshed, logbook, pointsman, roundhouse, signalbox and stationmaster are released, and the others are planned, among them ticketoffice for the user pools of applications. trainset sets it all up with one command.</desc>')
add(f'<rect width="{W}" height="{H}" rx="28" fill="{INK}"/>')
def icon(k,x,y,c):
    """48 x 48, drawn from its top left corner."""
    g=f'<g transform="translate({x} {y})" fill="none" stroke="{c}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">'
    p={
    # a cap with a badge
    "stationmaster":'<path d="M8 26c0-12 7-17 16-17s16 5 16 17z"/><path d="M4 32h40l-5 7H9z"/><circle cx="24" cy="19" r="3"/>',
    # a cabin on a base, with levers
    "signalbox":'<path d="M4 16L24 5l20 11z"/><path d="M9 16v14h30V16M13 30v13h22V30"/><path d="M18 30l-3-9M25 30v-9M32 30l3-9"/>',
    # a screen
    "yardmaster":'<rect x="5" y="8" width="38" height="25" rx="4"/><path d="M24 33v8M15 41h18M12 26l7-8 6 5 9-9"/>',
    # a prompt
    "yard":'<rect x="5" y="8" width="38" height="32" rx="4"/><path d="M13 18l7 6-7 6M25 31h10"/>',
    # a gate
    "gatehouse":'<path d="M7 42V15M41 42V15M3 42h42M7 15C12 4 36 4 41 15"/><path d="M15 42V24M24 42V20M33 42V24M7 28h34"/>',
    # a switch in the track
    "pointsman":'<path d="M4 34h40M10 34c14 0 14-20 30-20"/><path d="M34 7l7 7-7 7M38 28l6 6-6 6"/>',
    # a turntable with stalls
    "roundhouse":'<path d="M5 40a19 19 0 0 1 38 0z"/><path d="M24 40V21M24 40L11 26M24 40l13-14"/><path d="M19 13l5-7 5 7"/>',
    # a shed with a wagon door
    "goodshed":'<path d="M4 19L24 6l20 13"/><path d="M8 18v24h32V18"/><path d="M16 42V26h16v16M16 34h16"/>',
    # an open book of entries
    "logbook":'<path d="M24 12C18 7 11 7 5 9v30c6-2 13-2 19 3 6-5 13-5 19-3V9c-6-2-13-2-19 3zM24 12v30"/><path d="M11 18h7M11 25h7M30 18h7M30 25h7"/>',
    # waiting wagons
    "siding":'<rect x="3" y="18" width="12" height="13" rx="2"/><rect x="18" y="18" width="12" height="13" rx="2"/><rect x="33" y="18" width="12" height="13" rx="2"/><path d="M2 38h44"/>',
    # stacked crates
    "depot":'<rect x="6" y="25" width="17" height="16" rx="2"/><rect x="25" y="25" width="17" height="16" rx="2"/><rect x="15" y="7" width="17" height="16" rx="2"/>',
    # a row of lockers
    "lockers":'<rect x="6" y="6" width="36" height="36" rx="3"/><path d="M18 6v36M30 6v36M13 22v5M25 22v5M37 22v5"/>',
    # a book with lines
    "ledger":'<path d="M10 6h28v36H14a5 5 0 0 1-4-5z"/><path d="M17 15h14M17 23h14M17 31h9"/>',
    }[k]
    add(g+p+'</g>')
def card(x,y,w,name,job,like,c):
    built=name in RELEASED
    dash='' if built else ' stroke-dasharray="7 7"'
    add(f'<rect x="{x}" y="{y}" width="{w}" height="112" rx="16" fill="{INK}"/>')
    add(f'<rect x="{x}" y="{y}" width="{w}" height="112" rx="16" fill="{PANEL if built else INK}" stroke="{c}" stroke-width="{3 if built else 1.8}"{dash}/>')
    icon(name,x+18,y+20,c)
    text(x+82,y+42,name,22,PALE,700); text(x+82,y+66,job,16,PALE); text(x+82,y+89,like,14,DIM)
    state="released" if built else "in progress" if name in IN_PROGRESS else ""
    if state:
        wide=len(state)*7+18
        add(f'<rect x="{x+w-wide-14}" y="{y-11}" width="{wide}" height="22" rx="11" fill="{c}"/>')
        text(x+w-wide/2-14,y+4.5,state,13,INK,700,"middle")
def rail(d,c=LINE):
    # sleepers under two rails
    add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="22" stroke-dasharray="5 13"/>')
    add(f'<path d="{d}" fill="none" stroke="{DIM}" stroke-width="12"/>')
    add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="7"/>')
def wagon(x,y,c,label):
    add(f'<g><rect x="{x}" y="{y-30}" width="78" height="25" rx="5" fill="{c}"/><circle cx="{x+18}" cy="{y-2}" r="6" fill="{PALE}"/><circle cx="{x+60}" cy="{y-2}" r="6" fill="{PALE}"/>')
    text(x+39,y-12,label,14,INK,700,"middle"); add('</g>')
# heading
text(56,72,"marshalyard",38,PALE,800); text(56,102,"a cloud, drawn as a rail yard",19,DIM)
add(f'<rect x="920" y="62" width="34" height="20" rx="5" fill="{PANEL}" stroke="{PALE}" stroke-width="3"/>')
text(966,78,"released",16,PALE)
add(f'<rect x="1064" y="62" width="34" height="20" rx="5" fill="none" stroke="{DIM}" stroke-width="1.8" stroke-dasharray="5 5"/>')
text(1110,78,"planned",16,DIM)
# offices
text(56,145,"THE OFFICES: who may do what, and what should be running",15,DIM,600)
CW=276; G=21.33; X=[56+i*(CW+G) for i in range(4)]
X=[round(x) for x in X]
card(X[0],168,CW,"stationmaster","identity, permissions","like IAM",ROSE)
card(X[1],168,CW,"signalbox","control plane","like CloudFormation",ROSE)
card(X[2],168,CW,"yardmaster","control panel","like the AWS console",ROSE)
card(X[3],168,CW,"yard","command line","like the aws CLI",ROSE)
# tracks
text(56,336,"THE TRACKS: requests and events come in, functions run",15,DIM,600)
rail("M0 440H470C530 440 530 510 590 510H700")
rail("M0 580H470C530 580 530 510 590 510H1204")
add(f'<path d="M1206 490v40M1206 510h14" stroke="{ROSE}" stroke-width="7" stroke-linecap="round"/>')
wagon(6,434,BLUE,"HTTP"); wagon(6,574,AMBER,"event")
card(130,378,CW+10,"gatehouse","API gateway","like API Gateway",BLUE)
card(130,524,CW+10,"pointsman","event router","like EventBridge",AMBER)
wagon(585,504,GREEN,"call")
wagon(1070,504,GREEN,"reply")
card(690,454,CW+30,"roundhouse","runs functions","like Lambda",GREEN)
# the registry, which code is loaded from
add(f'<path d="M1030 434V474H1004M1011 467l-7 7 7 7" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
card(X[3],322,CW,"goodshed","code of functions","like ECR",GREEN)
# the logs, which the components and functions write
card(X[2],322,CW,"logbook","searchable logs","like CloudWatch",GREEN)
# storage
text(56,692,"THE SIDINGS AND SHEDS: where things wait and are kept",15,DIM,600)
card(X[0],708,CW,"siding","queue","like SQS",VIOLET)
card(X[1],708,CW,"depot","object storage","like S3",VIOLET)
card(X[2],708,CW,"lockers","key-value tables","like DynamoDB",VIOLET)
card(X[3],708,CW,"ledger","SQL databases","like RDS",VIOLET)
text(56,868,"Also planned:",16,DIM,600)
text(168,868,"timetable, events on a schedule  ·  coupler, database changes as events  ·  ticketoffice, user pools",16,PALE)
text(56,896,"Underneath it all:",16,DIM,600)
text(202,896,"telegraph, the Rust library that every component shares  ·  trainset, which installs it all with one command",16,PALE)
add('</svg>')
pathlib.Path(__file__).with_name("yard.svg").write_text("\n".join(o) + "\n")
