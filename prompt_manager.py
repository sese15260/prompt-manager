# 프롬프트 기본 데이터

prompts = [
    {
        "title": "블로그 글 작성 도우미",
        "content": "주어진 주제에 대해 읽기 쉽고 자연스러운 블로그 글을 작성해주세요.",
        "category": "텍스트 생성",
        "favorite": False
    },
    {
        "title": "제품 이미지 생성",
        "content": "제품의 특징이 잘 드러나는 세련된 광고 이미지를 생성해주세요.",
        "category": "이미지 생성",
        "favorite": False
    },
    {
        "title": "영상 광고 스크립트",
        "content": "제품의 장점을 강조하는 짧고 몰입감 있는 광고 영상 스크립트를 작성해주세요.",
        "category": "영상 생성",
        "favorite": False
    }
]


# 프롬프트 추가
def add_prompt():
    print("\n=== 프롬프트 추가 ===")

    while True:
        title = input("제목: ").strip()

        if title:
            break

        print("제목은 비워둘 수 없습니다. 다시 입력해주세요.")

    while True:
        content = input("내용: ").strip()

        if content:
            break

        print("내용은 비워둘 수 없습니다. 다시 입력해주세요.")

    categories = [
        "텍스트 생성",
        "이미지 생성",
        "영상 생성",
        "페르소나",
        "자동화",
        "기타"
    ]

    print("\n카테고리 선택:")

    for i, category in enumerate(categories, 1):
        print(f"{i}) {category}")

    while True:
        category_choice = input("선택: ").strip()

        if category_choice.isdigit():
            category_number = int(category_choice)

            if 1 <= category_number <= len(categories):
                category = categories[category_number - 1]
                break

        print("올바른 카테고리 번호를 입력해주세요.")

    new_prompt = {
        "title": title,
        "content": content,
        "category": category,
        "favorite": False
    }

    prompts.append(new_prompt)

    print("\n프롬프트가 추가되었습니다!")


# 프롬프트 목록
def show_list():
    print("\n=== 프롬프트 목록 ===")

    if not prompts:
        print("등록된 프롬프트가 없습니다.")
        return

    for i, prompt in enumerate(prompts, 1):
        favorite = " ⭐" if prompt["favorite"] else ""

        print(
            f"{i}. [{prompt['category']}] "
            f"{prompt['title']}{favorite}"
        )

    print(f"\n총 {len(prompts)}개의 프롬프트")

# 카테고리별 조회
def show_by_category():
    print("\n=== 카테고리별 조회 ===")

    categories = [
        "텍스트 생성",
        "이미지 생성",
        "영상 생성",
        "페르소나",
        "자동화",
        "기타"
    ]

    for i, category in enumerate(categories, 1):
        print(f"{i}) {category}")

    while True:
        choice = input("선택: ").strip()

        if choice.isdigit():
            category_number = int(choice)

            if 1 <= category_number <= len(categories):
                selected_category = categories[category_number - 1]
                break

        print("올바른 카테고리 번호를 입력해주세요.")

    print(f"\n[{selected_category}] 카테고리 프롬프트")

    found = []

    for i, prompt in enumerate(prompts, 1):
        if prompt["category"] == selected_category:
            favorite = " ⭐" if prompt["favorite"] else ""
            print(f"{i}. {prompt['title']}{favorite}")
            found.append(prompt)

    if not found:
        print("해당 카테고리에 등록된 프롬프트가 없습니다.")
    else:
        print(f"\n총 {len(found)}개의 프롬프트")

# 프롬프트 검색
def search_prompt():
    print("\n=== 프롬프트 검색 ===")

    keyword = input("검색어: ").strip().lower()

    if not keyword:
        print("검색어를 입력해주세요.")
        return

    found = []

    for i, prompt in enumerate(prompts, 1):
        title = prompt["title"].lower()
        content = prompt["content"].lower()

        if keyword in title or keyword in content:
            favorite = " ⭐" if prompt["favorite"] else ""

            print(
                f"{i}. [{prompt['category']}] "
                f"{prompt['title']}{favorite}"
            )

            found.append(prompt)

    if not found:
        print("검색 결과가 없습니다.")
    else:
        print(f"\n{len(found)}개의 프롬프트를 찾았습니다.")

# 프롬프트 상세 보기
def show_detail():
    print("\n=== 프롬프트 상세 보기 ===")

    if not prompts:
        print("등록된 프롬프트가 없습니다.")
        return

    number = input("번호 입력: ").strip()

    if not number.isdigit():
        print("올바른 번호를 입력해주세요.")
        return

    index = int(number) - 1

    if index < 0 or index >= len(prompts):
        print("존재하지 않는 프롬프트 번호입니다.")
        return

    prompt = prompts[index]

    favorite = "⭐" if prompt["favorite"] else "없음"

    print("\n" + "─" * 30)
    print(f"제목: {prompt['title']}")
    print(f"카테고리: {prompt['category']}")
    print(f"즐겨찾기: {favorite}")
    print("─" * 30)
    print("내용:")
    print(prompt["content"])
    print("─" * 30)

# 즐겨찾기 관리
def manage_favorite():
    print("\n=== 즐겨찾기 관리 ===")

    if not prompts:
        print("등록된 프롬프트가 없습니다.")
        return

    while True:
        number = input("프롬프트 번호 입력: ").strip()

        if number.isdigit():
            index = int(number) - 1

            if 0 <= index < len(prompts):
                prompt = prompts[index]

                if prompt["favorite"]:
                    prompt["favorite"] = False
                    print(
                        f"'{prompt['title']}'의 즐겨찾기를 해제했습니다."
                    )
                else:
                    prompt["favorite"] = True
                    print(
                        f"'{prompt['title']}'를 즐겨찾기에 추가했습니다."
                    )

                break

        print("올바른 프롬프트 번호를 입력해주세요.")

# 즐겨찾기 목록
def show_favorites():
    print("\n=== 즐겨찾기 목록 ===")

    found = []

    for i, prompt in enumerate(prompts, 1):
        if prompt["favorite"]:
            print(
                f"{i}. [{prompt['category']}] "
                f"{prompt['title']} ⭐"
            )
            found.append(prompt)

    if not found:
        print("즐겨찾기한 프롬프트가 없습니다.")
    else:
        print(f"\n총 {len(found)}개의 즐겨찾기")

# 메뉴 출력
def show_menu():
    print("\n=== 나만의 프롬프트 관리 ===")
    print("1. 프롬프트 추가")
    print("2. 프롬프트 목록")
    print("3. 카테고리별 조회")
    print("4. 프롬프트 검색")
    print("5. 프롬프트 상세 보기")
    print("6. 즐겨찾기 관리")
    print("7. 즐겨찾기 목록")
    print("0. 종료")


# 프로그램 실행
while True:
    show_menu()

    choice = input("선택: ")

    if choice == "1":
        add_prompt()

    elif choice == "2":
        show_list()

    elif choice == "3":
        show_by_category()

    elif choice == "4":
        search_prompt()

    elif choice == "5":
        show_detail()


    elif choice == "6":
        manage_favorite()

    elif choice == "7":
        show_favorites()

    elif choice == "0":
        print("프로그램을 종료합니다.")
        break

    else:
        print("아직 준비 중인 기능입니다.")