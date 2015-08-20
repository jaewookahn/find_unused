# 미사용 아이무비 클립 찾기 #
2015.8.8일에 git repo화

1. 2014년 가을 크래시 당시 파일들을 복구하던 중 옛날 (2011~2012) 아이무비 클립들 중 미사용분이 많음을 알게 됨
2. 아이무비 프로젝트 파일들이 파싱 가능 (Proxies): 사용한 클립들 파악 (...proxies*.txt)

     ````sh
     find . | grep Proxies > imovie_project_proxies.txt
     ````

     ````sh
     grep -i "mov$" imovie_project_proxies.txt > imovie_project_proxies2.txt
     ````

3. 2에서 클립이름들 추출

    ````sh
    ./extract_clip_names.py |sort|uniq > extr_files.txt
    ````

4. 3과 이벤트 파일들 (apple-event-files.txt) 비교, 미사용 파일 추출

    ````sh
    find_unused.py -> unused_found.txt
    ````

### TODOs ###

1. ~~Apple만 파악한 것으로 보임: 확인~~

### 확인 (2015.8.19) ###
1. unused_found.txt : Apple 이벤트 중 사용되지 않은 클립들 (사용된 클립들: extr_files.txt)

    ````sh
    python find_unused.py |grep -v cache
    ````

2. unused_found_{data2/main}.txt 추가함 (2015/8/8)
3. Commit bc1ee3a 관련, extr_files.txt 문제없음 (Main과 상관없음, 프로세스 확인 결과 정확함: 위)

---

### 최종 결과물 ###

````
-rw-rw-r--  1 aeleekim  staff    73827 Oct  5  2014 unused_found.txt
-rw-r--r--  1 aeleekim  staff     6823 Aug  8 22:45 unused_found_data2.txt
-rw-r--r--  1 aeleekim  staff     1832 Aug  8 22:50 unused_found_main.txt
````

* Nex클립은 clip-date time.mov 형식이므로 위치이동이 있더라도 파일이름으로 찾기 쉬움. 
* 아이폰 클립은 img_#.mov 형식이므로 위험할 수 있으나 수가 적음
* clip: 387, img: 61