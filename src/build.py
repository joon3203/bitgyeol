"""계산(bit.js, grow.js)과 강의 자료(lecture.js)를 shell.html에 넣는다."""
import pathlib
h=pathlib.Path(__file__).parent
(h.parent/'index.html').write_text((h/'shell.html').read_text('utf-8').replace('/*CORE*/','\n'.join((h/f).read_text('utf-8') for f in('bit.js','grow.js','lecture.js'))),'utf-8')
