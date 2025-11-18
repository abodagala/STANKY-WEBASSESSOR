#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import argparse
import requests
from colorama import Fore, Style

from core.banner import show_banner
from core.analyzer import analyze_url
from core.scorer import score_findings
from core.utils import safe_print, Color
from core.crawler import Crawler
from modules.reporting import generate_report


# الإعدادات الافتراضية (قابلة للتغيير)
DEFAULT_THREADS = 5
DEFAULT_MAX_PAGES = 20
AUTO_OPEN_REPORT = True


def cyber_menu():
    print(Fore.CYAN + r"""
╔═════════════════════════════════════════════════════╗
║            STANKY-WebAssessor — Cyber Menu          ║
╠═════════════════════════════════════════════════════╣
║  1)  فحص سريع (Quick Scan)                           ║
║  2)  فحص كامل (Full Scan)                            ║
║  3)  فحص مخصص (Custom Scan)                          ║
╠═════════════════════════════════════════════════════╣
║  4)  فتح آخر تقرير                                   ║
║  5)  تنظيف التقارير القديمة                         ║
╠═════════════════════════════════════════════════════╣
║  6)  عرض الإعدادات الحالية                            ║
║  7)  تعديل الإعدادات                                  ║
╠═════════════════════════════════════════════════════╣
║  8)  فحص الاتصال بالإنترنت                           ║
║  9)  خروج                                            ║
╚═════════════════════════════════════════════════════╝
""" + Style.RESET_ALL)

    return input(Fore.MAGENTA + "اختر رقم العملية: " + Style.RESET_ALL).strip()



def start_scan(url, threads, max_pages):
    safe_print(f"[•] بدء تحليل الهدف: {url}", Color.CYAN)

    # فحص رئيسي
    response, info = analyze_url(url)
    if not response:
        safe_print("[!] لا يمكن الوصول للموقع.", Color.RED)
        return

    # الزاحف
    safe_print("[•] بدء عملية الزحف...", Color.GREEN)
    crawler = Crawler(url, threads, max_pages)
    crawled_pages = crawler.start()
    safe_print(f"[✓] تم جمع {len(crawled_pages)} صفحة.", Color.GREEN)

    # التقييم
    score = score_findings(info)
    safe_print(f"[+] مستوى الخطورة: {score['level']} ({score['score']})", Color.MAGENTA)

    # التقرير
    generate_report(url, info, crawled_pages, score)

    safe_print("\n[✓] انتهى الفحص! التقرير جاهز.", Color.GREEN)



def show_settings():
    print(Fore.CYAN + "\nالإعدادات الحالية:\n" + Style.RESET_ALL)
    print(f" • عدد الخيوط (threads): {DEFAULT_THREADS}")
    print(f" • عدد صفحات الزاحف القصوى: {DEFAULT_MAX_PAGES}")
    print(f" • فتح التقرير تلقائيًا: {'نعم' if AUTO_OPEN_REPORT else 'لا'}\n")



def edit_settings():
    global DEFAULT_THREADS, DEFAULT_MAX_PAGES, AUTO_OPEN_REPORT

    print(Fore.CYAN + "\nتعديل الإعدادات:\n" + Style.RESET_ALL)
    try:
        DEFAULT_THREADS = int(input("عدد الخيوط (threads): "))
        DEFAULT_MAX_PAGES = int(input("عدد صفحات الزاحف: "))
        auto = input("فتح التقرير بعد الفحص؟ (y/n): ").lower().strip()
        AUTO_OPEN_REPORT = (auto == "y")
        print(Fore.GREEN + "\n[✓] تم تحديث الإعدادات.\n" + Style.RESET_ALL)
    except:
        print(Fore.RED + "[!] خطأ في الإدخال." + Style.RESET_ALL)



def open_last_report():
    reports_dir = "data/reports"
    if not os.path.exists(reports_dir):
        print(Fore.RED + "[!] لا توجد تقارير بعد." + Style.RESET_ALL)
        return

    reports = sorted(os.listdir(reports_dir))
    if not reports:
        print(Fore.RED + "[!] لا توجد تقارير." + Style.RESET_ALL)
        return

    last = reports[-1]
    path = os.path.abspath(os.path.join(reports_dir, last))
    print(Fore.GREEN + f"[✓] فتح التقرير: {path}" + Style.RESET_ALL)
    os.system(f"xdg-open 'file://{path}'")



def clean_reports():
    reports_dir = "data/reports"
    if not os.path.exists(reports_dir):
        print(Fore.RED + "[!] لا يوجد مجلد تقارير." + Style.RESET_ALL)
        return

    for f in os.listdir(reports_dir):
        os.remove(os.path.join(reports_dir, f))

    print(Fore.GREEN + "[✓] تم تنظيف جميع التقارير القديمة." + Style.RESET_ALL)



def check_internet():
    print("[•] فحص الاتصال...")
    try:
        requests.get("https://google.com", timeout=4)
        print(Fore.GREEN + "[✓] الإنترنت يعمل." + Style.RESET_ALL)
    except:
        print(Fore.RED + "[✗] لا يوجد اتصال." + Style.RESET_ALL)



def main():
    show_banner()

    while True:
        choice = cyber_menu()

        if choice == "1":
            url = input("ادخل الرابط: ")
            start_scan(url, threads=3, max_pages=10)

        elif choice == "2":
            url = input("ادخل الرابط: ")
            start_scan(url, threads=10, max_pages=40)

        elif choice == "3":
            url = input("ادخل الرابط: ")
            t = int(input("عدد الخيوط: "))
            m = int(input("أقصى عدد صفحات: "))
            start_scan(url, threads=t, max_pages=m)

        elif choice == "4":
            open_last_report()

        elif choice == "5":
            clean_reports()

        elif choice == "6":
            show_settings()

        elif choice == "7":
            edit_settings()

        elif choice == "8":
            check_internet()

        elif choice == "9":
            print(Fore.CYAN + "\n[✓] تم الإنهاء. إلى اللقاء." + Style.RESET_ALL)
            break

        else:
            print(Fore.RED + "[!] خيار غير صحيح، حاول مرة أخرى." + Style.RESET_ALL)



if __name__ == "__main__":
    main()

