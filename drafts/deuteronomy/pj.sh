# pj.sh IN OUT REPORT [skip...] : pairs with ⏎⏎ as paragraph breaks
python3 -c "import sys;t=open(sys.argv[1],encoding='utf8').read().replace('\n\n','⏎⏎');open(sys.argv[2],'w',encoding='utf8').write(t)" $1 $2
o=$2; python3 pairs.py $2 $3 "${@:4}"
python3 -c "import sys;t=open(sys.argv[1],encoding='utf8').read().replace('⏎⏎','\n\n');open(sys.argv[1],'w',encoding='utf8').write(t)" $o
