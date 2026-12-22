import json,openpyxl,glob
from wordfreq import zipf_frequency as z
W={w['id']:w for w in json.load(open('/home/user/keio-sho-eitango/app/words.json'))}
wb=openpyxl.load_workbook(glob.glob('/mnt/project-files/keio_sho_eigo/saidankan/*.xlsx')[0],read_only=True)
A=[r[5] for r in list(wb.worksheets[0].iter_rows(values_only=True))[1:]]
D=[(r[0],r[6]) for r in list(wb.worksheets[1].iter_rows(values_only=True))[1:]]
DROP=set('''oat glue automobile ninth cashier croissant soy rake manga calorie casino blouse chilly diner dining doughnut eighth gasoline gin grocery lens lime lobster magnet mattress noodle panda pianist pistol saxophone selfie sushi tango tempura titan titanic trillion yarn yeast frizzy macho grannie buckle byte gluten gourmet hostess knight ostrich sip spool sprinkler sprocket startup yuppie sweeten warthog camcorder cartwheel prof grizzly gazelle doormat windowsill wicker shorten sharpen deepen enlarge cleanup usable onwards frustrating knob misunderstood mistaken billionaire dopamine metro insert automobile ale crockery dynamite gamble gambler loop lounge physicist crane hurricane jerk juggle spit canyon franchise crust pigeonhole tinker rover grease rifle telegraph cockpit globalized mower manga sculptor cement cyclone tonne easel dough polarisation boulder grindstone adrenaline binary neutron silicon aerosol coax_ macro shepherd marsh strap trillion cellular titanic telecommuting wicked orient oriental smuggling diversified unusable introverted immaterial_ anglophone distil hale aft'''.split())
ids=[i for i in A if W[i]['w'] not in DROP]
if __name__=='__main__':
    miss=DROP-{W[i]['w'] for i in A};print('not found',miss)
    print(len(ids))
    s=[W[i] for i in ids]
    print('rel empty',sum(not w['rel'] for w in s),'n empty',sum(not w['n'] for w in s),'ph',sum(not w['ph'] for w in s),'e',sum(not w['e'] for w in s))
    for w in sorted(s,key=lambda w:(-w['y'],-z(w['w'],'en'))): print(w['id'],w['w'],w['pos'],w['m'],'|',w['rel'],'|',w['n'],sep='\t')
