import openpyxl,json,collections,re,glob
wb=openpyxl.load_workbook('/mnt/project-files/keio_sho_eigo/慶應商学部_英語_単語集計_1996-2026.xlsx',read_only=True)
rows=list(wb['全単語'].iter_rows(values_only=True))
hdr=rows[0]; rows=rows[1:]
json.dump([list(r[:11]) for r in rows],open('allrows.json','w'),ensure_ascii=False)
