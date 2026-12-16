# THE FIVE SEALS - build
# Needs cc65 (cc65, ca65, ld65) on PATH and Python 3.
CC65   ?= cc65
CA65   ?= ca65
LD65   ?= ld65
# Windows installs Python as "python"; its "python3" is usually a Microsoft Store stub.
ifeq ($(OS),Windows_NT)
PYTHON ?= python
else
PYTHON ?= python3
endif
JSNES  ?= test/node_modules/jsnes/dist/jsnes.min.js
CFLAGS  = -t nes -Oirs -Cl -g --add-source
ROM     = build/fiveseals.nes

OBJS = build/crt0.o build/sound.o build/gen_sound.o build/main.o build/gen_data.o build/gen_world.o

all: $(ROM)

build/chr.bin build/boss.bin src/gen_data.c src/gen_world.c src/gen_data.h src/gen_sound.s: tools/build.py tools/art.py assets/world.txt
	$(PYTHON) tools/build.py

build/%.s: src/%.c src/gen_data.h src/lib.h
	$(CC65) $(CFLAGS) -o $@ $<

build/%.o: build/%.s
	$(CA65) -g -o $@ $<

build/crt0.o: src/crt0.s build/chr.bin build/boss.bin
	$(CA65) -g -o $@ src/crt0.s

build/sound.o: src/sound.s
	$(CA65) -g -o $@ $<

build/gen_sound.o: src/gen_sound.s
	$(CA65) -g -o $@ $<

$(ROM): $(OBJS) src/fiveseals.cfg
	$(LD65) -C src/fiveseals.cfg -o $@ $(OBJS) nes.lib -m build/map.txt --dbgfile build/fiveseals.dbg
	@echo "Built $@"

# refresh the committed ROM and browser build (needs: npm ci --prefix test)
dist: $(ROM)
	cp $(ROM) dist/FiveSeals.nes
	$(PYTHON) tools/build_web.py $(JSNES) dist/web.html

clean:
	rm -f build/*.o build/*.s build/chr.bin $(ROM) build/map.txt build/fiveseals.dbg

.PHONY: all dist clean
