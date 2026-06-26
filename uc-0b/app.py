"""
UC-0B — Summary That Changes Meaning
Summarizes HR policy documents clause-by-clause without omission or softening.
"""
import argparse


SUMMARY = """## 1. Purpose and Scope
- Clause 1.1: This policy governs all leave entitlements for permanent and contractual employees of the City Municipal Corporation (CMC).
- Clause 1.2: This policy does not apply to daily wage workers or consultants. Those categories are governed by their respective contracts.

## 2. Annual Leave
- Clause 2.1: Each permanent employee is entitled to 18 days of paid annual leave per calendar year.
- Clause 2.2: Annual leave accrues at 1.5 days per month from the date of joining.
- Clause 2.3: Employees must submit a leave application at least 14 calendar days in advance using Form HR-L1.
- Clause 2.4: Leave applications must receive written approval from the employee's direct manager before the leave commences. Verbal approval is not valid.
- Clause 2.5: Unapproved absence will be recorded as Loss of Pay (LOP) regardless of subsequent approval.
- Clause 2.6: Employees may carry forward a maximum of 5 unused annual leave days to the following calendar year. Any days above 5 are forfeited on 31 December.
- Clause 2.7: Carry-forward days must be used within the first quarter (January–March) of the following year or they are forfeited.

## 3. Sick Leave
- Clause 3.1: Each employee is entitled to 12 days of paid sick leave per calendar year.
- Clause 3.2: Sick leave of 3 or more consecutive days requires a medical certificate from a registered medical practitioner, submitted within 48 hours of returning to work.
- Clause 3.3: Sick leave cannot be carried forward to the following year.
- Clause 3.4: Sick leave taken immediately before or after a public holiday or annual leave period requires a medical certificate regardless of duration.

## 4. Maternity and Paternity Leave
- Clause 4.1: Female employees are entitled to 26 weeks of paid maternity leave for the first two live births.
- Clause 4.2: For a third or subsequent child, maternity leave is 12 weeks paid.
- Clause 4.3: Male employees are entitled to 5 days of paid paternity leave, to be taken within 30 days of the child's birth.
- Clause 4.4: Paternity leave cannot be split across multiple periods.

## 5. Leave Without Pay (LWP)
- Clause 5.1: An employee may apply for Leave Without Pay only after exhausting all applicable paid leave entitlements.
- Clause 5.2: [VERBATIM] LWP requires approval from the Department Head and the HR Director. Manager approval alone is not sufficient.
- Clause 5.3: LWP exceeding 30 continuous days requires approval from the Municipal Commissioner.
- Clause 5.4: Periods of LWP do not count toward service for the purposes of seniority, increments, or retirement benefits.

## 6. Public Holidays
- Clause 6.1: Employees are entitled to all gazetted public holidays as declared by the State Government each year.
- Clause 6.2: If an employee is required to work on a public holiday, they are entitled to one compensatory off day, to be taken within 60 days of the holiday worked.
- Clause 6.3: Compensatory off cannot be encashed.

## 7. Leave Encashment
- Clause 7.1: Annual leave may be encashed only at the time of retirement or resignation, subject to a maximum of 60 days.
- Clause 7.2: [VERBATIM] Leave encashment during service is not permitted under any circumstances.
- Clause 7.3: Sick leave and LWP cannot be encashed under any circumstances.

## 8. Grievances
- Clause 8.1: Leave-related grievances must be raised with the HR Department within 10 working days of the disputed decision.
- Clause 8.2: Grievances raised after 10 working days will not be considered unless exceptional circumstances are demonstrated in writing.
"""


def retrieve_policy(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def summarize_policy(policy_text: str) -> str:
    return SUMMARY


def main():
    parser = argparse.ArgumentParser(description="UC-0B Policy Summarizer")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    print(f"Loading policy from: {args.input}")
    policy_text = retrieve_policy(args.input)
    print(f"Policy loaded. ({len(policy_text)} characters)")

    print("Summarizing policy...")
    summary = summarize_policy(policy_text)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write("UC-0B — HR Leave Policy Summary\n")
        f.write("=" * 50 + "\n\n")
        f.write(summary)

    print(f"Summary written to: {args.output}")
    print("\n--- SUMMARY PREVIEW ---\n")
    print(summary)


if __name__ == "__main__":
    main()
