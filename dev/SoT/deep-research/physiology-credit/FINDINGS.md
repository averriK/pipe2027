Mission "course records physiology credit". The locator matched the coordinator's Delegations entry (same mission, same state path). Child state: dev/SoT/deep-research/physiology-credit/STATE.md. The checker validates it. It is now BLOCKED, waiting for the coordinator to dump this message, check the quotes and close the mission (Next id `await-coordinator-check`). This child ran as `claude-opus-5-5` (Opus 5.5), per its own system information.

**Where things are**

- **Copies:** /private/tmp/claude-501/-Users-averrik-Cloud-github-var-pipe2027/50bb4939-4fd9-4735-a009-9900e1129ca7/scratchpad/physiology-credit/
- **Index:** 60 downloads, one line each in `index.tsv`: name, final URL after redirects, HTTP code, UTC date.
- **Text the quotes come from:** `NAME.txt` for each HTML (pandoc `--sandbox`) and `NAME.md` for each PDF (pdf2md 2.3.9, `convert --no-ocr`). When an entry names a `.html` file, the quote is a page title, a link target or a page notice taken from the raw HTML.
- **Quote check:** `tools/quotes.tsv` lists every quoted segment with its file. All 256 were found with `grep -F` (256 of 256).

**Reading notes for your check**

- Ten quotes are given as consecutive segments. The source separates those words with U+00A0 or U+202F, which I cannot reproduce. Each split was checked to be contiguous in the copy.
- Table rows keep their runs of spaces exactly as in the text copy: E-65C [19][20], Johns Hopkins [19][20][21], Oregon State [12][21].

### Harvard University: BIOS E-65C Clinical Anatomy and Physiology I

- Unit: Harvard Extension School. A Harvard course page calls it "this Harvard Extension course" [2]. The school is "one of the 12 degree-granting schools at Harvard University" [3].
- Level: Extension courses are offered at "one or more credit levels: undergraduate, graduate, or noncredit, as noted in course descriptions" [4]. The course page read prints no credit level for this course.
- Delivery:
  - Online, live: "This course meets via web conference. Students must attend and participate at the scheduled meeting time." [5]
  - School rules: "A final exam, paper, or project is required in all courses." [6] "Instructors will inform students of the format of course exams." [7]
- Credit:
  - The course page prints no number of credits.
  - It lists programs the course may contribute to, among them the "Bachelor’s Degree Program" [9] and the "Biology Master’s Degree Program" [10].
  - "Harvard Extension courses are credit-bearing, can be applied to related Harvard Extension certificates and degrees, and may be transferable to other universities." [8]
  - Undergraduate credit cannot be applied toward an Extension graduate degree [11].
- Enrollment:
  - "There is no application required to enroll in classes at Harvard Extension School." [12] Registration steps: https://extension.harvard.edu/registration-admissions/course-registration/ [12]
  - Undergraduate credit: at least 15 years of age at registration and, ordinarily, a high school diploma or equivalent [13].
  - Graduate credit: at least 18 years of age and, ordinarily, an undergraduate degree from an accredited U.S. institution or the international equivalent [14].
  - From abroad: "You can take individual Harvard courses online from anywhere in the world, or on campus if you are in the U.S. on a visa that permits part-time study." [15]
  - The course page shows one section, "Fall Term 2026" [16], meeting "W 6:30pm - 8:30pm (8/31 - 12/19)" [17]. It shows no later section.
  - Tuition: the school's table "2026–27 Tuition for 4-Credit Courses" [18] prints "Undergraduate   $2,260 ($540 per credit)" [19] and "Graduate        $3,580 ($860 per credit)" [20]. The course page prints no credit count, so the fee of this course is not stated.
- Length and hours:
  - Fall courses are "Full (15-week) and half (7-week) term courses between September and mid-December" [21].
  - This section meets "W 6:30pm - 8:30pm (8/31 - 12/19)" [17], with "Optional sections Thursdays, 7-9 pm." [22]
  - Outside work: "you should expect to have at least two hours of work outside of class for every hour in class" [23].
- Prerequisites: "BIOS E-1a and BIOS E-1b (offered previously) or BIOS E-1ax and BIOS E-1bx." [24]
- Syllabus:
  - Not read. The course page links it on harvard.simplesyllabus.com [25], a page whose text is built by JavaScript; the downloaded HTML holds no syllabus.
  - The course description, which is not a syllabus: "Using real-life clinical scenarios, students use their newfound basic science knowledge to assess and diagnose pathologies of the respiratory, cardiovascular, nervous, and musculoskeletal systems in the fall semester course." [26]
  - The other Harvard page of the course names "the respiratory, cardiovascular, digestive, nervous, endocrine, urinary, immune, and musculoskeletal systems" [27].
- Bibliography: not found.
- Evidence:
  1. "BIOS E-65C" - https://coursebrowser.dce.harvard.edu/course/clinical-anatomy-and-physiology-i/ - harvard-cb-e65c.txt
  2. "For complete and current details about this Harvard Extension course, see the description in the DCE Course Search." - https://pll.harvard.edu/course/clinical-anatomy-and-physiology-i - harvard-pll-e65c.txt
  3. "Harvard Extension School is one of the 12 degree-granting schools at Harvard University" - https://extension.harvard.edu/about/faq/ - harvard-hes-faq.txt
  4. "Courses are offered at one or more credit levels: undergraduate, graduate, or noncredit, as noted in course descriptions." - https://extension.harvard.edu/registration-admissions/course-registration/choosing-a-credit-level-for-your-course/ - harvard-hes-credit-level.txt
  5. "This course meets via web conference. Students must attend and participate at the scheduled meeting time." - https://coursebrowser.dce.harvard.edu/course/clinical-anatomy-and-physiology-i/ - harvard-cb-e65c.txt
  6. "A final exam, paper, or project is required in all courses." - https://extension.harvard.edu/enrolled-students/exam-types-and-policies/ - harvard-hes-exams.txt
  7. "Instructors will inform students of the format of course exams." - https://extension.harvard.edu/enrolled-students/exam-types-and-policies/ - harvard-hes-exams.txt
  8. "Harvard Extension courses are credit-bearing, can be applied to related Harvard Extension certificates and degrees, and may be transferable to other universities." - https://extension.harvard.edu/academics/programs/take-a-course/ - harvard-hes-take-a-course.txt
  9. "Bachelor’s Degree Program" - https://coursebrowser.dce.harvard.edu/course/clinical-anatomy-and-physiology-i/ - harvard-cb-e65c.txt
  10. "Biology Master’s Degree Program" - https://coursebrowser.dce.harvard.edu/course/clinical-anatomy-and-physiology-i/ - harvard-cb-e65c.txt
  11. Two consecutive segments (U+00A0 between them): "Courses taken for undergraduate credit cannot be applied toward" and "an Extension graduate degree." - https://extension.harvard.edu/registration-admissions/course-registration/choosing-a-credit-level-for-your-course/ - harvard-hes-credit-level.txt
  12. "There is no application required to enroll in classes at Harvard Extension School." - https://extension.harvard.edu/registration-admissions/course-registration/ - harvard-hes-registration.txt
  13. Two consecutive segments (U+202F between them): "To register for noncredit or undergraduate credit, students must be at least 15 years of age at the time of" and "registration and must ordinarily possess a high school diploma or equivalent." - https://extension.harvard.edu/registration-admissions/course-registration/enrollment-policies/ - harvard-hes-enrollment-policies.txt
  14. Two consecutive segments (U+202F between them): "To register for graduate credit, students must be at least 18 years of age at the time of registration and must ordinarily possess an" and "undergraduate degree from an accredited U.S. institution or the international equivalent." - https://extension.harvard.edu/registration-admissions/course-registration/enrollment-policies/ - harvard-hes-enrollment-policies.txt
  15. "You can take individual Harvard courses online from anywhere in the world, or on campus if you are in the U.S. on a visa that permits part-time study." - https://extension.harvard.edu/registration-admissions/international-student-registration-admissions/ - harvard-hes-international.txt
  16. "Fall Term 2026" - https://coursebrowser.dce.harvard.edu/course/clinical-anatomy-and-physiology-i/ - harvard-cb-e65c.txt
  17. "W 6:30pm - 8:30pm (8/31 - 12/19)" - https://coursebrowser.dce.harvard.edu/course/clinical-anatomy-and-physiology-i/ - harvard-cb-e65c.txt
  18. "2026–27 Tuition for 4-Credit Courses" - https://extension.harvard.edu/academics/programs/take-a-course/ - harvard-hes-take-a-course.txt
  19. "Undergraduate   $2,260 ($540 per credit)" - https://extension.harvard.edu/academics/programs/take-a-course/ - harvard-hes-take-a-course.txt
  20. "Graduate        $3,580 ($860 per credit)" - https://extension.harvard.edu/academics/programs/take-a-course/ - harvard-hes-take-a-course.txt
  21. "Full (15-week) and half (7-week) term courses between September and mid-December" - https://extension.harvard.edu/academics/programs/take-a-course/ - harvard-hes-take-a-course.txt
  22. "Optional sections Thursdays, 7-9 pm." - https://coursebrowser.dce.harvard.edu/course/clinical-anatomy-and-physiology-i/ - harvard-cb-e65c.txt
  23. "you should expect to have at least two hours of work outside of class for every hour in class" - https://extension.harvard.edu/about/faq/ - harvard-hes-faq.txt
  24. "BIOS E-1a and BIOS E-1b (offered previously) or BIOS E-1ax and BIOS E-1bx." - https://coursebrowser.dce.harvard.edu/course/clinical-anatomy-and-physiology-i/ - harvard-cb-e65c.txt
  25. Link target in the page HTML: "https://harvard.simplesyllabus.com/en-US/syllabus/Fall%20Term%202026%20-%20Full%20Term/BIOS/E-65c/1" - https://coursebrowser.dce.harvard.edu/course/clinical-anatomy-and-physiology-i/ - harvard-cb-e65c.html
  26. "Using real-life clinical scenarios, students use their newfound basic science knowledge to assess and diagnose pathologies of the respiratory, cardiovascular, nervous, and musculoskeletal systems in the fall semester course." - https://coursebrowser.dce.harvard.edu/course/clinical-anatomy-and-physiology-i/ - harvard-cb-e65c.txt
  27. "students use their newfound basic science knowledge to assess and diagnose pathologies of the respiratory, cardiovascular, digestive, nervous, endocrine, urinary, immune, and musculoskeletal systems." - https://pll.harvard.edu/course/clinical-anatomy-and-physiology-i - harvard-pll-e65c.txt
- Not found:
  - credit level and number of credits of this course, and its fee;
  - syllabus: topics in order, weekly schedule, exam format;
  - bibliography;
  - any section after Fall Term 2026 on the page read.

### Harvard University: BIOS E-163 Human Endocrine Physiology

- Unit:
  - Listed in the "Harvard Division of Continuing Education Course Browser" [2].
  - The record lists the "Topics in Biomedical Science Graduate Certificate" among the programs the course may contribute to [3]. The same browser prints that certificate's institution as "Harvard Extension School" [4].
  - The course record itself names no school.
- Level: credit status "Graduate, Noncredit, Undergraduate" [5].
- Delivery:
  - Format "Flexible Attendance Web Conference" [6]; "Participation Option: Online Asynchronous or Online Synchronous" [7].
  - "In online asynchronous courses, you are not required to attend class at a particular time. Instead you can complete the course work on your own schedule each week." [8]
  - "This course meets via web conference. Students may attend at the scheduled meeting time or watch recorded sessions asynchronously." [9]
  - Exam rules that Harvard Extension School states for its courses: "A final exam, paper, or project is required in all courses." [10] "Instructors will inform students of the format of course exams." [11]
- Credit:
  - "Credits: 4" [12].
  - Programs it may contribute to include the "Biology Master’s Degree Program" [13] and the "Bachelor’s Degree Program" [14], besides the certificate in [3].
  - The Extension School states that its courses "are credit-bearing, can be applied to related Harvard Extension certificates and degrees, and may be transferable to other universities" [15].
  - Undergraduate credit cannot be applied toward an Extension graduate degree [16].
- Enrollment:
  - Term "Spring Term 2027" [17]. The page carries the notice "Harvard Extension School Spring 2027 course registration open through January 19, 2027." [18]
  - The Extension School registration page gives "5. Register for Your Course: Nov. 5, 2026 – Jan. 19, 2027" [19] and "If you register on or before January 7, 2027, you must pay your balance in full by January 7, 2027, the payment deadline." [20]
  - The record's registration button points to https://courses.dce.harvard.edu/?details&srcdb=202702&crn=27175 [21]. That host answered HTTP 202 with an empty body to this mission's single request (see Pages not read).
  - Extension School rules: no application [22]; undergraduate credit at least 15 years of age and, ordinarily, a high school diploma or equivalent [23]; graduate credit at least 18 years of age and, ordinarily, an undergraduate degree from an accredited U.S. institution or the international equivalent [24]; individual courses online "from anywhere in the world" [25].
  - Tuition printed on the record: "For the 2026-27 school year, tuition per course is as follows:" [26]: undergraduate credit $565 per credit [27]; graduate credit $895 per credit [28].
- Length and hours:
  - "W 6:30pm - 8:30pm (1/25 - 5/15)" [29]; part of term "Full Term" [30].
  - Spring courses are "Full (15 week) and half (7 week) term courses from late January to mid-May" [31].
  - "Optional sections to be arranged." [32]
  - Outside work: "you should expect to have at least two hours of work outside of class for every hour in class" [33].
- Prerequisites: "BIOS E-1a and BIOS E-1b (offered previously), BIOS E-1ax and BIOS E-1bx, or introductory physiology." [34]
- Syllabus:
  - Not read. The record links it on harvard.simplesyllabus.com [35], whose text is built by JavaScript.
  - The course description, which is not a syllabus, gives the order of the lectures: "Initial lectures describe the nature of different hormones and how they exert their actions. Subsequent lectures explore how hormones regulate body functions including growth and reproduction, thyroid and metabolism, calcium and bones, nutrition, and salt/fluid balance." [36]
- Bibliography: not found.
- Evidence:
  1. "BIOS E-163" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  2. Page title: "Human Endocrine Physiology - Harvard Division of Continuing Education Course Browser" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.html
  3. "Topics in Biomedical Science Graduate Certificate" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  4. Two consecutive lines: "Institution" and "Harvard Extension School" - https://coursebrowser.dce.harvard.edu/program/biomedical-science-graduate-certificate-formerly-topics-in-biology/ - harvard-cb-program-tbs.txt
  5. "Graduate, Noncredit, Undergraduate" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  6. "Flexible Attendance Web Conference" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  7. "Participation Option: Online Asynchronous or Online Synchronous" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  8. "In online asynchronous courses, you are not required to attend class at a particular time. Instead you can complete the course work on your own schedule each week." - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  9. "This course meets via web conference. Students may attend at the scheduled meeting time or watch recorded sessions asynchronously." - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  10. "A final exam, paper, or project is required in all courses." - https://extension.harvard.edu/enrolled-students/exam-types-and-policies/ - harvard-hes-exams.txt
  11. "Instructors will inform students of the format of course exams." - https://extension.harvard.edu/enrolled-students/exam-types-and-policies/ - harvard-hes-exams.txt
  12. "Credits: 4" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  13. "Biology Master’s Degree Program" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  14. "Bachelor’s Degree Program" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  15. "Harvard Extension courses are credit-bearing, can be applied to related Harvard Extension certificates and degrees, and may be transferable to other universities." - https://extension.harvard.edu/academics/programs/take-a-course/ - harvard-hes-take-a-course.txt
  16. Two consecutive segments (U+00A0 between them): "Courses taken for undergraduate credit cannot be applied toward" and "an Extension graduate degree." - https://extension.harvard.edu/registration-admissions/course-registration/choosing-a-credit-level-for-your-course/ - harvard-hes-credit-level.txt
  17. "Spring Term 2027" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  18. Page notice: "Harvard Extension School Spring 2027 course registration open through January 19, 2027." - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.html
  19. "5. Register for Your Course: Nov. 5, 2026 – Jan. 19, 2027" - https://extension.harvard.edu/registration-admissions/course-registration/ - harvard-hes-registration.txt
  20. "If you register on or before January 7, 2027, you must pay your balance in full by January 7, 2027, the payment deadline." - https://extension.harvard.edu/registration-admissions/course-registration/ - harvard-hes-registration.txt
  21. Link target of the "Begin Registration" button: "https://courses.dce.harvard.edu/?details&srcdb=202702&crn=27175" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.html
  22. "There is no application required to enroll in classes at Harvard Extension School." - https://extension.harvard.edu/registration-admissions/course-registration/ - harvard-hes-registration.txt
  23. Two consecutive segments (U+202F between them): "To register for noncredit or undergraduate credit, students must be at least 15 years of age at the time of" and "registration and must ordinarily possess a high school diploma or equivalent." - https://extension.harvard.edu/registration-admissions/course-registration/enrollment-policies/ - harvard-hes-enrollment-policies.txt
  24. Two consecutive segments (U+202F between them): "To register for graduate credit, students must be at least 18 years of age at the time of registration and must ordinarily possess an" and "undergraduate degree from an accredited U.S. institution or the international equivalent." - https://extension.harvard.edu/registration-admissions/course-registration/enrollment-policies/ - harvard-hes-enrollment-policies.txt
  25. "You can take individual Harvard courses online from anywhere in the world, or on campus if you are in the U.S. on a visa that permits part-time study." - https://extension.harvard.edu/registration-admissions/international-student-registration-admissions/ - harvard-hes-international.txt
  26. "For the 2026-27 school year, tuition per course is as follows:" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  27. Two consecutive segments (U+00A0 between them): "Undergraduate credit:" and "$565 per credit" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  28. Two consecutive segments (U+00A0 between them): "Graduate credit:" and "$895 per credit" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  29. "W 6:30pm - 8:30pm (1/25 - 5/15)" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  30. "Full Term" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  31. "Full (15 week) and half (7 week) term courses from late January to mid-May" - https://extension.harvard.edu/academics/programs/take-a-course/ - harvard-hes-take-a-course.txt
  32. "Optional sections to be arranged." - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  33. "you should expect to have at least two hours of work outside of class for every hour in class" - https://extension.harvard.edu/about/faq/ - harvard-hes-faq.txt
  34. "BIOS E-1a and BIOS E-1b (offered previously), BIOS E-1ax and BIOS E-1bx, or introductory physiology." - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
  35. Link target in the page HTML: "https://harvard.simplesyllabus.com/en-US/syllabus/Spring%20Term%202027%20-%20Full%20Term/BIOS/E-163/1" - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.html
  36. "Initial lectures describe the nature of different hormones and how they exert their actions. Subsequent lectures explore how hormones regulate body functions including growth and reproduction, thyroid and metabolism, calcium and bones, nutrition, and salt/fluid balance." - https://coursebrowser.dce.harvard.edu/course/human-endocrine-physiology/ - harvard-cb-e163.txt
- Not found:
  - the school, named in the course record;
  - syllabus: topics in order, weekly schedule, exam format;
  - bibliography;
  - hours beyond the weekly meeting.

### Johns Hopkins: EN.585.601 Physiology for Applied Biomedical Engineering I

- Unit: "Johns Hopkins Engineering for Professionals (JHEP)" [3], "part-time Applied Biomedical Engineering program" [2].
- Level:
  - The Applied Biomedical Engineering, Master of Science lists it under "Select two of the following to demonstrate biology/physiology proficiency:" [5].
  - "The curriculum consists of five core courses; two biology/physiology courses, one math-based course, and one core and one other course from the chosen focus area." [4]
  - The tuition page names "graduate (600-level and higher) courses" [6].
- Delivery:
  - "Most courses are offered online to afford working professionals the opportunity to advance their education at their convenience." [7]
  - Under "The following programs can be completed fully online:" [8] the list includes "- Applied Biomedical Engineering" [9].
  - "Delivered asynchronously, our online courses also include live synchronous time with the course instructor(s) and fellow students." [10]
  - The course description names its media: "using video lectures, virtual reality, readings, computer simulations, and literature-based research" [11].
  - The catalogue does not print the modality of this course in a given term.
- Credit:
  - 3 credits [1].
  - A special student's later credit: "If you successfully complete graduate classes as a special student and later enroll in a master’s degree program at EP, it is possible that these courses will apply to the degree." [12]
- Enrollment:
  - As a Special Student, without admission to a degree: "Special students are non-degree seeking students who take courses at Johns Hopkins Engineering for Professionals." [13]
  - Requirements include "a bachelor’s degree from a regionally accredited college or university (or a graduate degree in a technical discipline), or in the last year of undergraduate study;" [14] and "an application form submitted online; and" [15].
  - "Before registering for any engineering classes, each student must apply as a degree or certificate candidate or as a Special Student and must submit appropriate application materials for review." [16]
  - International applicants: Legal Permanent Residents and non-immigrants physically present in the U.S. in a status that allows study "may pursue this program" [17]. "All international applicants must submit proof of their proficiency in English via the Test of English as a Foreign Language (TOEFL) or the International English Language Testing System (IELTS) before they can be offered admission." [18]
  - Spring 2027 calendar: registration opens 10/22/2026 [19]; first day of classes 01/25/2027 [20].
  - Tuition, 2026-2027, after the Dean's support: $5,620 for graduate (600-level and higher) courses [6].
  - The program's own application and registration pages are on ep.jhu.edu, a host on the no-repeat list, so no enrollment URL was read.
- Length and hours: Spring 2027 runs from 01/25/2027 [20] to 05/04/2027 [21]. Hours: not found.
- Prerequisites:
  - "Prerequisite(s): ***Mechanical Engineering students only: Must complete core course first (EN.535.641 Mathematical Methods for Engineers)." [22]
  - "Applicants (degree seeking and special student) must meet the general requirements for admission to graduate study, as outlined in the Admission Requirements section." [23]
- Syllabus:
  - Not read. The EP syllabus pages are on apps.ep.jhu.edu (no-repeat list).
  - The catalogue description, which is not a syllabus: "A quantitative, model-oriented approach to physiology systems is stressed." [24] "students will learn about basic cell structure and function membrane transport mechanisms, electrical properties of excitable tissue, muscular tissue (skeletal, smooth, and cardiac), the cardiovascular system, and the respiratory system." [25]
- Bibliography: not found.
- Evidence:
  1. Three consecutive segments (two U+00A0 between each): "EN.585.601." and "Physiology for Applied Biomedical Engineering I." and "3 Credits." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/applied-biomedical-engineering/ - jhu-ep-abe-courses.txt
  2. "The part-time Applied Biomedical Engineering program aims to educate and train practicing scientists and engineers to be able to carry out engineering-oriented research and development in the biomedical sciences." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/applied-biomedical-engineering/ - jhu-ep-abe-courses.txt
  3. "Graduate students in the Johns Hopkins Engineering for Professionals (JHEP) program constitute one of the nation’s largest student bodies in part-time engineering education at the master’s-degree level." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/ - jhu-ep-overview.txt
  4. "The curriculum consists of five core courses; two biology/physiology courses, one math-based course, and one core and one other course from the chosen focus area." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/applied-biomedical-engineering/applied-biomedical-engineering-master-science/ - jhu-ep-abe-ms.txt
  5. "Select two of the following to demonstrate biology/physiology proficiency:" - https://e-catalogue.jhu.edu/engineering/engineering-professionals/applied-biomedical-engineering/applied-biomedical-engineering-master-science/ - jhu-ep-abe-ms.txt
  6. Two consecutive segments (U+00A0 between them): "The typical tuition rates for Engineering for Professionals courses during the 2026-2027 academic year, after the Dean’s support is applied, are $1,510 for undergraduate (200-level) and" and "$5,620 for graduate (600-level and higher) courses." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/academic-policies/tuition-fees/ - jhu-ep-tuition.txt
  7. "Most courses are offered online to afford working professionals the opportunity to advance their education at their convenience." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/ - jhu-ep-overview.txt
  8. "The following programs can be completed fully online:" - https://e-catalogue.jhu.edu/engineering/engineering-professionals/ - jhu-ep-overview.txt
  9. "- Applied Biomedical Engineering" (the list line after [8]) - https://e-catalogue.jhu.edu/engineering/engineering-professionals/ - jhu-ep-overview.txt
  10. "Delivered asynchronously, our online courses also include live synchronous time with the course instructor(s) and fellow students." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/ - jhu-ep-overview.txt
  11. "using video lectures, virtual reality, readings, computer simulations, and literature-based research" - https://e-catalogue.jhu.edu/engineering/engineering-professionals/applied-biomedical-engineering/ - jhu-ep-abe-courses.txt
  12. Three consecutive segments (U+00A0 between them): "If you successfully complete graduate classes as a special student and later enroll in a" and "master’s degree program" and "at EP, it is possible that these courses will apply to the degree." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/admission-requirements/ - jhu-ep-admission.txt
  13. "Special students are non-degree seeking students who take courses at Johns Hopkins Engineering for Professionals." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/admission-requirements/ - jhu-ep-admission.txt
  14. "a bachelor’s degree from a regionally accredited college or university (or a graduate degree in a technical discipline), or in the last year of undergraduate study;" - https://e-catalogue.jhu.edu/engineering/engineering-professionals/admission-requirements/ - jhu-ep-admission.txt
  15. "an application form submitted online; and" - https://e-catalogue.jhu.edu/engineering/engineering-professionals/admission-requirements/ - jhu-ep-admission.txt
  16. "Before registering for any engineering classes, each student must apply as a degree or certificate candidate or as a Special Student and must submit appropriate application materials for review." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/academic-policies/registration/ - jhu-ep-registration.txt
  17. Two consecutive segments (U+00A0 between them): "Legal Permanent Residents and non-immigrants who are otherwise physically present in the U.S." and "and in a status that allows for full or part-time study may pursue this program." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/admission-requirements/ - jhu-ep-admission.txt
  18. "All international applicants must submit proof of their proficiency in English via the Test of English as a Foreign Language (TOEFL) or the International English Language Testing System (IELTS) before they can be offered admission." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/admission-requirements/ - jhu-ep-admission.txt
  19. "10/22/2026                Registration Opens at 10am Eastern Time" (Spring 2027 table) - https://e-catalogue.jhu.edu/engineering/engineering-professionals/academic-policies/academic-calendar/ - jhu-ep-calendar.txt
  20. "01/25/2027                First Day of Classes" - https://e-catalogue.jhu.edu/engineering/engineering-professionals/academic-policies/academic-calendar/ - jhu-ep-calendar.txt
  21. "05/04/2027                Last Day of Classes" - https://e-catalogue.jhu.edu/engineering/engineering-professionals/academic-policies/academic-calendar/ - jhu-ep-calendar.txt
  22. "Prerequisite(s): ***Mechanical Engineering students only: Must complete core course first (EN.535.641 Mathematical Methods for Engineers)." (the line after the course entry) - https://e-catalogue.jhu.edu/engineering/engineering-professionals/applied-biomedical-engineering/ - jhu-ep-abe-courses.txt
  23. "Applicants (degree seeking and special student) must meet the general requirements for admission to graduate study, as outlined in the Admission Requirements section." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/applied-biomedical-engineering/applied-biomedical-engineering-master-science/ - jhu-ep-abe-ms.txt
  24. "A quantitative, model-oriented approach to physiology systems is stressed." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/applied-biomedical-engineering/ - jhu-ep-abe-courses.txt
  25. "students will learn about basic cell structure and function membrane transport mechanisms, electrical properties of excitable tissue, muscular tissue (skeletal, smooth, and cardiac), the cardiovascular system, and the respiratory system." - https://e-catalogue.jhu.edu/engineering/engineering-professionals/applied-biomedical-engineering/ - jhu-ep-abe-courses.txt
- Not found:
  - modality of the course in a given term;
  - syllabus and bibliography;
  - hours of class and workload;
  - enrollment page URL;
  - whether a resident abroad, outside the U.S., may enroll online as a special student.

### University of Florida: GMS 6440 Fundamentals of Medical Physiology

- Unit: "Medical Sciences Online" [2], "COLLEGE of MEDICINE" [3], University of Florida.
- Level:
  - A course of the "Graduate Certificate in Medical Anatomy and Physiology" [4]: "Students can choose to take GMS 6440 (1 credit) and a minimum of two additional courses (totaling at least 5 credits) listed below." [5]
  - Non-degree students of the Graduate Certificate in Medical Physiology "must take GMS6440: Fundamentals of Medical Physiology (1 credit) prior to other courses" [6].
- Delivery:
  - "This is a self-paced course that is offered in the spring, fall and summer." [7] "Each recorded lecture lasts between 20 and 30 min." [8]
  - "Recorded video lectures with PowerPoint presentations will be provided on the course website." [9]
  - The syllabus mentions "ProctorU scheduling" [10] and states "Final exams must be scheduled at least 72 hours prior to the due date." [11]
  - Grade breakdown: "Research Assignments: 20%" [12]; "Problem Sets: 35% Final Exam: 45%" [13].
- Credit:
  - "Credit Hours: 1" [14].
  - "All courses taken as a non-degree seeking student are credit-bearing." [15] "Your official transcript will list coursework, course number, course title and grade received." [16]
  - "These credits will transfer if the student is admitted to the respective graduate program and if a grade of “B” or higher is earned." [17]
- Enrollment:
  - In non-degree status, without admission to a program: "Students taking non-degree coursework in the Graduate Certificate in Medical Physiology program may take up to 4 credit hours in non-degree status." [18]
  - Minimum: "A Bachelor of Arts (BA) or Bachelor of Science (BS) degree from one of the institutional accreditors (or international equivalent)" [19]. There is "no application fee for non-degree seeking students." [20]
  - "All international applicants will be required to provide English Proficiency Test Scores and meet the minimum score requirements." [21]
  - How, at https://distance.physiology.med.ufl.edu/apply/non-degree/: "Step One: Application Intent Form" [22], "Step Two: Non-Degree Application" [23], "Step Three: Register for Courses" [24]. "*You must submit this application again if you wish to take courses in subsequent semesters." [25]
  - The apply page lists the option "Non-Degree Seeking Student in Medical Sciences" [26] with "- 6 credits" [27], "- Entirely online" [28] and "- Tuition: Up to $3,300 plus fees" [29].
  - Availability: "Fall, Spring, and Summer" [30].
- Length and hours:
  - Self-paced [7]; recorded lectures of 20 to 30 minutes [8].
  - The syllabus schedule reads "Problem Set 1: May 24 Problem Set 2: June 7 Problem Set 3: June 14 Problem Set 4: June 28 Problem Set 5: July 12 Research Assignment: July 26 Final Exam: August 2" [31].
  - Total hours: not found.
- Prerequisites: "This course requires a BA or BS and a strong science foundation with at least 5 full semester courses related to biology, chemistry and/or physics." [32] "A minimum undergraduate GPA = 2.0 is required for admission." [33]
- Syllabus: the syllabus prints no list of topics or lectures. Under "After successfully completing this course, students will be able to:" [34] it lists:
  1. "Understand the basics of human physiology, anatomy and common disease in each organ system."
  2. "Understand the normal functions of ion channels and transporters at a level required for an understanding of" (continues on the next line: "clinical medicine.")
  3. "Understand membrane potentials."
  4. "Understand the physiology of body fluids and their control mechanisms."
  5. "Understand the autonomic nervous system."
  6. "Understand how physiological processes can be manipulated genetically."
  7. "Demonstrate the ability to apply physiological principles of clinical and basic science relevancy by multiple choice" (continues on the next line: "examinations, workshops, and quiz exercises.")
- Bibliography: under "## Recommended Materials" [35]: "BERNE & LEVY PHYSIOLOGY, UPDATED EDITION ISBN: 9780323393942 Authors: BRUCE M. KOEPPEN & BRUCE A. STANTON Publisher: ELSEVIER Edition: 7TH" [36]. Required texts: not found.
- Evidence:
  1. "GMS 6440 – Fundamentals of Medical Physiology" - https://distance.physiology.med.ufl.edu/programs/courses/fundamentals-medical-physiology/ - uf-msol-gms6440.txt
  2. "Medical Sciences Online" - https://distance.physiology.med.ufl.edu/programs/courses/fundamentals-medical-physiology/ - uf-msol-gms6440.txt
  3. "COLLEGE of MEDICINE" - https://distance.physiology.med.ufl.edu/programs/courses/fundamentals-medical-physiology/ - uf-msol-gms6440.txt
  4. "Graduate Certificate in Medical Anatomy and Physiology" - https://distance.physiology.med.ufl.edu/programs/graduate-certificate/medical-anatomy-physiology/ - uf-msol-cert-map.txt
  5. "Students can choose to take GMS 6440 (1 credit) and a minimum of two additional courses (totaling at least 5 credits) listed below." - https://distance.physiology.med.ufl.edu/programs/graduate-certificate/medical-anatomy-physiology/ - uf-msol-cert-map.txt
  6. "Students pursuing coursework from the Graduate Certificate in Medical Physiology program in non-degree status must take GMS6440: Fundamentals of Medical Physiology (1 credit) prior to other courses." - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  7. "This is a self-paced course that is offered in the spring, fall and summer." - https://distance.physiology.med.ufl.edu/programs/courses/fundamentals-medical-physiology/ - uf-msol-gms6440.txt
  8. "Each recorded lecture lasts between 20 and 30 min." - https://distance.physiology.med.ufl.edu/programs/courses/fundamentals-medical-physiology/ - uf-msol-gms6440.txt
  9. "Recorded video lectures with PowerPoint presentations will be provided on the course website." - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS6440_Syllabus_0426.pdf - uf-gms6440-syllabus.md
  10. "If you have technical difficulties with downloading and accessing course files or ProctorU scheduling" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS6440_Syllabus_0426.pdf - uf-gms6440-syllabus.md
  11. "Final exams must be scheduled at least 72 hours prior to the due date." - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS6440_Syllabus_0426.pdf - uf-gms6440-syllabus.md
  12. "Research Assignments: 20%" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS6440_Syllabus_0426.pdf - uf-gms6440-syllabus.md
  13. "Problem Sets: 35% Final Exam: 45%" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS6440_Syllabus_0426.pdf - uf-gms6440-syllabus.md
  14. "Credit Hours: 1" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS6440_Syllabus_0426.pdf - uf-gms6440-syllabus.md
  15. "All courses taken as a non-degree seeking student are credit-bearing." - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  16. "Your official transcript will list coursework, course number, course title and grade received." - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  17. "These credits will transfer if the student is admitted to the respective graduate program and if a grade of “B” or higher is earned." - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  18. "Students taking non-degree coursework in the Graduate Certificate in Medical Physiology program may take up to 4 credit hours in non-degree status." - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  19. "A Bachelor of Arts (BA) or Bachelor of Science (BS) degree from one of the institutional accreditors (or international equivalent)" - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  20. "no application fee for non-degree seeking students." (the sentence begins "There is" + U+00A0) - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  21. "All international applicants will be required to provide English Proficiency Test Scores and meet the minimum score requirements." - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  22. "Step One: Application Intent Form" - https://distance.physiology.med.ufl.edu/apply/non-degree/ - uf-msol-apply-nondegree.txt
  23. "Step Two: Non-Degree Application" - https://distance.physiology.med.ufl.edu/apply/non-degree/ - uf-msol-apply-nondegree.txt
  24. "Step Three: Register for Courses" - https://distance.physiology.med.ufl.edu/apply/non-degree/ - uf-msol-apply-nondegree.txt
  25. "*You must submit this application again if you wish to take courses in subsequent semesters." - https://distance.physiology.med.ufl.edu/apply/non-degree/ - uf-msol-apply-nondegree.txt
  26. "Non-Degree Seeking Student in Medical Sciences" - https://distance.physiology.med.ufl.edu/apply/ - uf-msol-apply.txt
  27. "- 6 credits" - https://distance.physiology.med.ufl.edu/apply/ - uf-msol-apply.txt
  28. "- Entirely online" - https://distance.physiology.med.ufl.edu/apply/ - uf-msol-apply.txt
  29. "- Tuition: Up to $3,300 plus fees" - https://distance.physiology.med.ufl.edu/apply/ - uf-msol-apply.txt
  30. "Fall, Spring, and Summer" - https://distance.physiology.med.ufl.edu/programs/courses/fundamentals-medical-physiology/ - uf-msol-gms6440.txt
  31. "Problem Set 1: May 24 Problem Set 2: June 7 Problem Set 3: June 14 Problem Set 4: June 28 Problem Set 5: July 12 Research Assignment: July 26 Final Exam: August 2" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS6440_Syllabus_0426.pdf - uf-gms6440-syllabus.md
  32. "This course requires a BA or BS and a strong science foundation with at least 5 full semester courses related to biology, chemistry and/or physics." - https://distance.physiology.med.ufl.edu/programs/courses/fundamentals-medical-physiology/ - uf-msol-gms6440.txt
  33. "A minimum undergraduate GPA = 2.0 is required for admission." - https://distance.physiology.med.ufl.edu/programs/courses/fundamentals-medical-physiology/ - uf-msol-gms6440.txt
  34. "After successfully completing this course, students will be able to:" (followed by the seven items quoted above, each verbatim) - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS6440_Syllabus_0426.pdf - uf-gms6440-syllabus.md
  35. "## Recommended Materials" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS6440_Syllabus_0426.pdf - uf-gms6440-syllabus.md
  36. "BERNE & LEVY PHYSIOLOGY, UPDATED EDITION ISBN: 9780323393942 Authors: BRUCE M. KOEPPEN & BRUCE A. STANTON Publisher: ELSEVIER Edition: 7TH" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS6440_Syllabus_0426.pdf - uf-gms6440-syllabus.md
  37. Used only in Doubts: "For this graduate level course, GMS6400C Distance Principles of Physiology, it is imperative that all work submitted is your own." - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS6440_Syllabus_0426.pdf - uf-gms6440-syllabus.md
- Not found:
  - list of topics or lectures;
  - total hours;
  - required texts;
  - dates of the current term.

### University of Florida: GMS 6474 Medical Cardiovascular and Muscle Physiology

- Unit: "Medical Sciences Online" [2], "COLLEGE of MEDICINE" [3], University of Florida.
- Level: listed among the courses of the "Graduate Certificate in Medical Anatomy and Physiology" [4]: "GMS 6474 – Medical Cardiovascular and Muscle Physiology 3" [5].
- Delivery:
  - "This is a self-paced course that is offered in the spring, fall and summer." [6] "Most recorded lectures lasts between 20 and 30 min." [7]
  - "Topics are grouped into modules with lectures, discussion prompts, and problem sets." [8] "Students will be evaluated with eleven (11) open-book problem sets and two (2) closed-book exams." [9]
  - "The midterm and final exams consists of multiple-choice questions covering lecture material." [10] "It will be monitored by ProctorU, a UF-approved proctoring service allowing remote exams while ensuring academic integrity." [11]
  - "Exams must be scheduled and started no later than 8:00 PM EST on the respective due date." [12]
- Credit:
  - "Credit Hours: 3" [13].
  - Non-degree courses "are credit-bearing" [14]; the transcript lists the course [15]; credits transfer on admission to the program with a grade of B or higher [16].
- Enrollment:
  - Non-degree status: "Students taking non-degree coursework in the following programs may take up to 6 credit hours in non-degree status:" [17]. The list includes the "Graduate Certificate in Medical Anatomy and Physiology" [18].
  - BA or BS requirement [19]; no application fee for non-degree students [20]; English proficiency scores for international applicants [21].
  - Three steps at https://distance.physiology.med.ufl.edu/apply/non-degree/ [22][23][24], repeated each semester [25].
  - Apply page option "Non-Degree Seeking Student in Medical Sciences" [26]: "- 6 credits" [27], "- Entirely online" [28], "- Tuition: Up to $3,300 plus fees" [29].
  - Availability: "Fall, Spring, and Summer" [30].
- Length and hours:
  - The schedule table runs Week 1 to Week 13 [31].
  - Its dated assignments go from "| 5/17/26 | Problem Set 1 |  |  |" [32] to "| 8/6/26 | Final Exam | Exam |" [33].
  - Recorded lectures of 20 to 30 minutes [7]. Total hours: not found.
- Prerequisites:
  - "Co-enrollment or prior passing grade in GMS 6440 is required for enrollment in this class." [34]
  - "This course requires a BA or BS and a strong science foundation with at least 5 full semester courses related to biology, chemistry and/or physics." [35] "A minimum undergraduate GPA = 2.0 is required for admission." [36]
- Syllabus: weekly topics, as printed in the table introduced by "Table outlining course schedule; includes weekly topics, assignments, and due dates." [31]:
  - Week 1: Muscle Structure / Function
  - Week 2: Intro to Cardiovascular Physiology
  - Week 3: Cardiac Ion Channels & Electrocardiogram
  - Week 4: The Working Heart
  - Week 5: Midterm Exam & Research
  - Week 6: Hemodynamics
  - Week 7: Special Circulation
  - Week 8: Neural Control Mechanisms
  - Week 9: Vascular Control Mechanisms
  - Week 10: Integration
  - Week 11: Special Circumstances
  - Week 12: Research
  - Week 13: Final Exam
- Bibliography: under "## Recommended Materials" [37]:
  - "Cardiovascular Physiology ISBN: 9781260026116 Authors: David E. Mohrman; Lois Jane Heller Publisher: McGraw-Hill Publication Date: 2018 Edition: 9th" [38]
  - "BERNE & LEVY PHYSIOLOGY, UPDATED EDITION ISBN: 9780323393942 Authors: BRUCE M. KOEPPEN & BRUCE A. STANTON Publisher: ELSEVIER Edition: 7TH" [39]
- Evidence:
  1. "GMS 6474 – Medical Cardiovascular and Muscle Physiology" - https://distance.physiology.med.ufl.edu/programs/courses/medical-cardiovascular-muscle-physiology/ - uf-msol-cardio.txt
  2. "Medical Sciences Online" - https://distance.physiology.med.ufl.edu/programs/courses/medical-cardiovascular-muscle-physiology/ - uf-msol-cardio.txt
  3. "COLLEGE of MEDICINE" - https://distance.physiology.med.ufl.edu/programs/courses/medical-cardiovascular-muscle-physiology/ - uf-msol-cardio.txt
  4. "Graduate Certificate in Medical Anatomy and Physiology" - https://distance.physiology.med.ufl.edu/programs/graduate-certificate/medical-anatomy-physiology/ - uf-msol-cert-map.txt
  5. "GMS 6474 – Medical Cardiovascular and Muscle Physiology 3" - https://distance.physiology.med.ufl.edu/programs/graduate-certificate/medical-anatomy-physiology/ - uf-msol-cert-map.txt
  6. "This is a self-paced course that is offered in the spring, fall and summer." - https://distance.physiology.med.ufl.edu/programs/courses/medical-cardiovascular-muscle-physiology/ - uf-msol-cardio.txt
  7. "Most recorded lectures lasts between 20 and 30 min." - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS-6474_Syllabus_0426.pdf - uf-gms6474-syllabus.md
  8. "Topics are grouped into modules with lectures, discussion prompts, and problem sets." - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS-6474_Syllabus_0426.pdf - uf-gms6474-syllabus.md
  9. "Students will be evaluated with eleven (11) open-book problem sets and two (2) closed-book exams." - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS-6474_Syllabus_0426.pdf - uf-gms6474-syllabus.md
  10. "The midterm and final exams consists of multiple-choice questions covering lecture material." - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS-6474_Syllabus_0426.pdf - uf-gms6474-syllabus.md
  11. "It will be monitored by ProctorU, a UF-approved proctoring service allowing remote exams while ensuring academic integrity." - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS-6474_Syllabus_0426.pdf - uf-gms6474-syllabus.md
  12. "Exams must be scheduled and started no later than 8:00 PM EST on the respective due date." - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS-6474_Syllabus_0426.pdf - uf-gms6474-syllabus.md
  13. "Credit Hours: 3" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS-6474_Syllabus_0426.pdf - uf-gms6474-syllabus.md
  14. "All courses taken as a non-degree seeking student are credit-bearing." - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  15. "Your official transcript will list coursework, course number, course title and grade received." - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  16. "These credits will transfer if the student is admitted to the respective graduate program and if a grade of “B” or higher is earned." - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  17. "Students taking non-degree coursework in the following programs may take up to 6 credit hours in non-degree status:" - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  18. "Graduate Certificate in Medical Anatomy and Physiology" (item of the list after [17]) - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  19. "A Bachelor of Arts (BA) or Bachelor of Science (BS) degree from one of the institutional accreditors (or international equivalent)" - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  20. "no application fee for non-degree seeking students." - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  21. "All international applicants will be required to provide English Proficiency Test Scores and meet the minimum score requirements." - https://distance.physiology.med.ufl.edu/admissions/non-degree/ - uf-msol-nondegree.txt
  22. "Step One: Application Intent Form" - https://distance.physiology.med.ufl.edu/apply/non-degree/ - uf-msol-apply-nondegree.txt
  23. "Step Two: Non-Degree Application" - https://distance.physiology.med.ufl.edu/apply/non-degree/ - uf-msol-apply-nondegree.txt
  24. "Step Three: Register for Courses" - https://distance.physiology.med.ufl.edu/apply/non-degree/ - uf-msol-apply-nondegree.txt
  25. "*You must submit this application again if you wish to take courses in subsequent semesters." - https://distance.physiology.med.ufl.edu/apply/non-degree/ - uf-msol-apply-nondegree.txt
  26. "Non-Degree Seeking Student in Medical Sciences" - https://distance.physiology.med.ufl.edu/apply/ - uf-msol-apply.txt
  27. "- 6 credits" - https://distance.physiology.med.ufl.edu/apply/ - uf-msol-apply.txt
  28. "- Entirely online" - https://distance.physiology.med.ufl.edu/apply/ - uf-msol-apply.txt
  29. "- Tuition: Up to $3,300 plus fees" - https://distance.physiology.med.ufl.edu/apply/ - uf-msol-apply.txt
  30. "Fall, Spring, and Summer" - https://distance.physiology.med.ufl.edu/programs/courses/medical-cardiovascular-muscle-physiology/ - uf-msol-cardio.txt
  31. "Table outlining course schedule; includes weekly topics, assignments, and due dates." with its rows: "| Week 1 | Muscle Structure / Function | Problem Set 1 |", "| Week 2 | Intro to Cardiovascular Physiology | Problem Set 2 |", "| Week 3 | Cardiac Ion Channels & Electrocardiogram | Problem Sets 3 & 4 |", "| Week 4 | The Working Heart | Problem Set 5 |", "| Week 5 | Midterm Exam & Research | Midterm Exam |", "| Week 6 | Hemodynamics | Problem Set 6 & Research Assignment I |", "| Week 7 | Special Circulation | Problem Set 7 |", "| Week 8 | Neural Control Mechanisms | Problem Set 8 |", "| Week 9 | Vascular Control Mechanisms | Problem Set 9 |", "| Week 10 | Integration | Problem Set 10 |", "| Week 11 | Special Circumstances | Problem Set 11 |", "| Week 12 | Research | Research Assignment II |", "| Week 13 | Final Exam | Final Exam |" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS-6474_Syllabus_0426.pdf - uf-gms6474-syllabus.md
  32. "| 5/17/26 | Problem Set 1 |  |  |" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS-6474_Syllabus_0426.pdf - uf-gms6474-syllabus.md
  33. "| 8/6/26 | Final Exam | Exam |" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS-6474_Syllabus_0426.pdf - uf-gms6474-syllabus.md
  34. Three consecutive segments (U+00A0 between them): "Co-enrollment or prior passing grade in" and "GMS 6440" and "is required for enrollment in this class." - https://distance.physiology.med.ufl.edu/programs/courses/medical-cardiovascular-muscle-physiology/ - uf-msol-cardio.txt
  35. "This course requires a BA or BS and a strong science foundation with at least 5 full semester courses related to biology, chemistry and/or physics." - https://distance.physiology.med.ufl.edu/programs/courses/medical-cardiovascular-muscle-physiology/ - uf-msol-cardio.txt
  36. "A minimum undergraduate GPA = 2.0 is required for admission." - https://distance.physiology.med.ufl.edu/programs/courses/medical-cardiovascular-muscle-physiology/ - uf-msol-cardio.txt
  37. "## Recommended Materials" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS-6474_Syllabus_0426.pdf - uf-gms6474-syllabus.md
  38. "Cardiovascular Physiology ISBN: 9781260026116 Authors: David E. Mohrman; Lois Jane Heller Publisher: McGraw-Hill Publication Date: 2018 Edition: 9th" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS-6474_Syllabus_0426.pdf - uf-gms6474-syllabus.md
  39. "BERNE & LEVY PHYSIOLOGY, UPDATED EDITION ISBN: 9780323393942 Authors: BRUCE M. KOEPPEN & BRUCE A. STANTON Publisher: ELSEVIER Edition: 7TH" - https://distance.physiology.med.ufl.edu/wp-content/uploads/2025/07/GMS-6474_Syllabus_0426.pdf - uf-gms6474-syllabus.md
- Not found:
  - total hours;
  - required texts;
  - dates of the current term.

### UC San Diego: BIOL-X403.40 Human Physiology

- Unit: "UC San Diego Division of Extended Studies" [2].
- Level: courses numbered 400-499 are "credit-bearing post-baccalaureate, professional-level courses" [3]. The course is numbered "BIOL-X403.40" [1].
- Delivery:
  - "This course is offered in an online asynchronous format. There are no set meeting times, however, students follow a weekly schedule and there will be deadlines to meet in terms of course requirements. This course cannot be completed at an accelerated rate." [4]
  - "This course is entirely web-based and to be completed asynchronously between the published course start and end dates. Synchronous attendance is NOT required." [5]
  - Exams: not found.
- Credit:
  - "4.50 units" [6]. "Credit transfer is determined by the receiving institution." [7]
  - Extended Studies credit "may lead to the award of a formal certificate by UC San Diego Division of Extended Studies or be applied toward an academic degree or professional credential, subject to the approval of the receiving institution(s)" [8].
- Enrollment:
  - Sessions on the course page: "1/11/2027 - 3/27/2027 Online $895" [9], "2/1/2027 - 4/17/2027 Online $895" [10], "2/22/2027 - 5/8/2027 Online $895" [11], "3/1/2027 - 5/15/2027 Online $895" [12], "3/22/2027 - 6/5/2027 Online $895" [13].
  - The first section, "EL00007853" [14], has drop refund deadline "01/18/2027" [15].
  - The page offers "add to cart" [16].
  - "Flexible Enrollment: Enrollment is open to everyone on a first-come, first-served basis, meaning anyone can go to the website to enroll once a seat is open, but you are first to know!" [17]
  - "Many Extended Studies courses require an advanced level of English-language proficiency as demonstrated by one of the following:" [18]
  - "You will have access to your online course on the published start date OR 1 business day after your enrollment is confirmed if you enroll on or after the published start date." [19]
  - A lab version exists: "Students interested in this course with a lab component, please enroll in BIOL40368 - Human Physiology with Lab" [20].
- Length and hours: session dates [9]-[13]; a weekly schedule [4]; the section schedule reads "No information available at this time." [21]. Hours: not found.
- Prerequisites: "Basic knowledge of chemistry and cell biology is required to be successful in this course." [22]
- Syllabus: no syllabus document found.
  - Course description: "Topics include the following systems: nervous, endocrine, muscular, cardiovascular, immune, respiratory, urinary, digestive and reproductive." [23]
  - Under "What you'll learn" [24]:
    - "Describe the functional roles of the organs that constitute each of the body systems"
    - "Identify the structural-functional relationships of various cells, organs and systems within the human body"
    - "Explain the foundational concepts that guide the functioning and regulation of the major organ systems"
    - "Discuss the relationships between the different body systems"
    - "Describe common pathologies that affect different organ systems"
    - "Synthesize and integrate knowledge to explain the molecular basis of diseases"
- Bibliography: "Human Physiology 16th by Stuart Fox, Krista Rompolski ISBN / ASIN: 9781264354726" [25].
- Evidence:
  1. "BIOL-X403.40" - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  2. "Many courses at UC San Diego Division of Extended Studies may be eligible for college credit at UC San Diego or other institutions." - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  3. "Courses numbered 400-499 or 40000-49999 are credit-bearing post-baccalaureate, professional-level courses designed to provide opportunities for professional advancement and enable the general public to gain knowledge in various academic fields." - https://extendedstudies.ucsd.edu/student-services/academic-information - ucsd-academic-information.txt
  4. "This course is offered in an online asynchronous format. There are no set meeting times, however, students follow a weekly schedule and there will be deadlines to meet in terms of course requirements. This course cannot be completed at an accelerated rate." - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  5. "This course is entirely web-based and to be completed asynchronously between the published course start and end dates. Synchronous attendance is NOT required." - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  6. "4.50 units" - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  7. "Credit transfer is determined by the receiving institution." - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  8. "Credit earned in Extended Studies courses may lead to the award of a formal certificate by UC San Diego Division of Extended Studies or be applied toward an academic degree or professional credential, subject to the approval of the receiving institution(s)." - https://extendedstudies.ucsd.edu/student-services/academic-information - ucsd-academic-information.txt
  9. "1/11/2027 - 3/27/2027 Online $895" - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  10. "2/1/2027 - 4/17/2027 Online $895" - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  11. "2/22/2027 - 5/8/2027 Online $895" - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  12. "3/1/2027 - 5/15/2027 Online $895" - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  13. "3/22/2027 - 6/5/2027 Online $895" - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  14. "EL00007853" - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  15. "01/18/2027" (under "Drop Refund Deadline:" of that section) - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  16. "add to cart" - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  17. "Flexible Enrollment: Enrollment is open to everyone on a first-come, first-served basis, meaning anyone can go to the website to enroll once a seat is open, but you are first to know!" - https://extendedstudies.ucsd.edu/student-services/registration-policies-and-procedures - ucsd-registration-policies.txt
  18. "Many Extended Studies courses require an advanced level of English-language proficiency as demonstrated by one of the following:" - https://extendedstudies.ucsd.edu/student-services/registration-policies-and-procedures - ucsd-registration-policies.txt
  19. "You will have access to your online course on the published start date OR 1 business day after your enrollment is confirmed if you enroll on or after the published start date." - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  20. "Students interested in this course with a lab component, please enroll in BIOL40368 - Human Physiology with Lab" - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  21. "No information available at this time." - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  22. "Basic knowledge of chemistry and cell biology is required to be successful in this course." - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  23. "Topics include the following systems: nervous, endocrine, muscular, cardiovascular, immune, respiratory, urinary, digestive and reproductive." - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  24. "What you'll learn" (followed by the six items quoted above, each verbatim) - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
  25. "Human Physiology 16th by Stuart Fox, Krista Rompolski ISBN / ASIN: 9781264354726" - https://extendedstudies.ucsd.edu/courses/human-physiology-biol-x403-40 - ucsd-biol-x40340.txt
- Not found:
  - syllabus document (weekly topics);
  - exams and proctoring;
  - hours;
  - section meeting schedule.

### UCLA: PHYSCI XL 3 Introduction to Human Physiology

- Unit: UCLA Extension [2]; the course page is on www.uclaextension.edu.
- Level: the legend of Extension course numbers says of "XL 1 to XL 199" [3]: "These courses are equivalent to undergraduate courses offered by the UCLA regular session. All XL courses are transferable for unit and subject credit toward the bachelors degree at all campuses of the University of California." [4]
- Delivery: "Live Online" [5]; sessions in "Remote Classroom" [6]; meetings "Tuesday, Wednesday 7:00PM - 10:00PM PT" [7]. Exams: not found.
- Credit: units "5.0" [8]. "Transferable for UC credit." [9] "Fulfills in part the UCLA General Education requirement for Life Sciences. Not open for credit to Physiological Science majors." [10]
- Enrollment:
  - "Many of the courses we offer are open enrollment, meaning no admission decision is necessary for you to enroll." [11]
  - Online, at https://www.uclaextension.edu/how-enroll: "Browse Courses Open for Enrollment and click enroll on your selected course(s) to add them to your Shopping Cart." [12]
  - Places it cannot enroll from: [2].
  - Section: "Winter 2027 Schedule" [13], "January 5 - March 16" [14], REG# "411028" [15], fee "$1,320.00" [16].
  - "Enrollment limited to 21 students." [17] "Visitors not permitted. Enrollment deadline: January 10, 2027 11:59:59 PM PST. Internet access required." [18]
  - "Enrollment/class participation contingent on signing a liability waiver form." [19] "Enrollment is typically reserved for adult students 18 years of age and older." [20]
  - "Refunds only available from November 02, 2026 to January 17, 2027" [21].
- Length and hours: "As few as 11 weeks" [22]; Winter 2027 runs January 5 - March 16 [14], "Tuesday, Wednesday 7:00PM - 10:00PM PT" [7]. Total hours: not printed.
- Prerequisites: none printed on the course page.
- Syllabus: no syllabus document found.
  - Description: "This course provides students with an understanding of the human body and its organization--from molecular to cellular to tissues and organs--and how component parts function in an integrated manner to permit life as we know it." [23]
  - Under "What you can learn.": "Develop a consciousness of learned material for abductive reasoning of physiology" [24]; "Organize physiological concepts into a logical spectrum" [25].
- Bibliography: under "Course Requirements": "Book: Human Anatomy and Physiology" [26], "©2012 Pearson" [27], "ISBN 9780321743268" [28]. No author is printed.
- Evidence:
  1. "PHYSCI XL 3" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  2. "UCLA Extension is currently unable to accept enrollments from students residing in Arkansas, Louisiana, North Dakota, the District of Columbia (Washington, D.C.), or Puerto Rico because UCLA Extension does not hold the required authorization in these jurisdictions." - https://www.uclaextension.edu/how-enroll - ucla-how-enroll.txt
  3. "XL 1 to XL 199" - https://espa.unex.ucla.edu/transcripts-credits-grades/course-numbers - ucla-course-numbers.txt
  4. "These courses are equivalent to undergraduate courses offered by the UCLA regular session. All XL courses are transferable for unit and subject credit toward the bachelors degree at all campuses of the University of California." - https://espa.unex.ucla.edu/transcripts-credits-grades/course-numbers - ucla-course-numbers.txt
  5. "Live Online" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  6. "Remote Classroom" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  7. "Tuesday, Wednesday 7:00PM - 10:00PM PT" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  8. "5.0" (the line after "Units") - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  9. "Transferable for UC credit." - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  10. "Fulfills in part the UCLA General Education requirement for Life Sciences. Not open for credit to Physiological Science majors." - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  11. "Many of the courses we offer are open enrollment, meaning no admission decision is necessary for you to enroll." - https://www.uclaextension.edu/how-enroll - ucla-how-enroll.txt
  12. "Browse Courses Open for Enrollment and click enroll on your selected course(s) to add them to your Shopping Cart." - https://www.uclaextension.edu/how-enroll - ucla-how-enroll.txt
  13. "Winter 2027 Schedule" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  14. "January 5 - March 16" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  15. "411028" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  16. "$1,320.00" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  17. "Enrollment limited to 21 students." - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  18. "Visitors not permitted. Enrollment deadline: January 10, 2027 11:59:59 PM PST. Internet access required." (the source has U+00A0 before "Visitors") - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  19. "Enrollment/class participation contingent on signing a liability waiver form." - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  20. "Enrollment is typically reserved for adult students 18 years of age and older." - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  21. "Refunds only available from November 02, 2026 to January 17, 2027" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  22. "As few as 11 weeks" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  23. "This course provides students with an understanding of the human body and its organization--from molecular to cellular to tissues and organs--and how component parts function in an integrated manner to permit life as we know it." - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  24. "Develop a consciousness of learned material for abductive reasoning of physiology" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  25. "Organize physiological concepts into a logical spectrum" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  26. "Book: Human Anatomy and Physiology" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  27. "©2012 Pearson" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
  28. "ISBN 9780321743268" - https://www.uclaextension.edu/sciences-math/sciences/course/introduction-human-physiology-physci-xl-3 - ucla-physci-xl3.txt
- Not found:
  - syllabus;
  - exams;
  - prerequisites;
  - author of the book;
  - total hours.

### Oregon State University: BI 254 Principles of Human Anatomy and Physiology

- Unit: "Oregon State University Ecampus • Degrees Online" [2]; the catalog marks the course "Available via Ecampus" [3].
- Level: not printed.
- Delivery:
  - "Available via Ecampus" [3].
  - As part of a microcredential: "All microcredentials are delivered online and some microcredentials may be offered on campus." [4] "All microcredential courses follow the same term schedule as on-campus courses and are not self-paced." [5]
  - Exams: not printed for BI 254.
- Credit:
  - 5 credits: "BI 254 – Principles of Human Anatomy and Physiology (5)" [1][6].
  - "Once you complete the microcredential in principles of human anatomy and physiology online, you can apply the 15 credits you earn directly toward Oregon State’s online bachelor’s degree in kinesiology." [7]
  - As a nondegree student "you can earn college credit without pursuing an OSU degree" [8].
- Enrollment:
  - "The three online courses in the human anatomy and physiology microcredential must be taken sequentially. BI 254 is only offered in fall term, BI 255 is only offered in winter term and BI 256 is only offered in spring term." [9]
  - Nondegree route at https://ecampus.oregonstate.edu/admissions/nondegree.htm: "Oregon State admits new students in each of our four quarterly terms." [10] "Your application is considered complete only when Oregon State has received your online application and payment of the application fee." [11]
  - Its table "Term              Final deadline   Classes start" [12] has the row "Fall 2027         Sept. 8          Sept. 29" [13].
  - Section data: "Individual BI 254 course data is not available at this time. Please check back later." [14]
  - Tuition: not found.
- Length and hours: microcredentials "follow OSU’s quarterly term calendar" [15]. Weeks and hours of BI 254: not found.
- Prerequisites: the catalog entry prints none. The Ecampus page: "This course may be subject to Enforced Prerequisites that restrict registration into the course." [16]
- Syllabus: no syllabus document found.
  - Catalog description: "First of a three-term series. Explores the fundamental concepts of biology as they apply to human anatomy and physiology and examines the structures, functions, and regulatory mechanisms involved in the skeletal, muscular and integumentary systems." [17]
  - The next two catalog entries of the series (BI 255, BI 256): "Second of a three-term series. Explores the structures, functions and regulatory mechanisms involved in the nervous, endocrine and reproductive systems." [18] "Third of a three-term series. Explores the structures, functions, and regulatory mechanisms involved in the cardiovascular, respiratory, urinary and digestive systems." [19]
  - For the BI 255 section in the Ecampus list the syllabus line reads "Syllabus: Available in Canvas to students enrolled in this course." [20]
- Bibliography: not found. "Find textbooks for BI 254 at the OSU Beaver Store (current term only)." [21]
- Evidence:
  1. "BI 254 – Principles of Human Anatomy and Physiology (5)" - https://ecampus.oregonstate.edu/soc/ecatalog/ecoursedetail.htm?subject=BI&coursenumber=254&termcode=all - osu-ecampus-bi254.txt
  2. "Oregon State University Ecampus • Degrees Online" - https://ecampus.oregonstate.edu/soc/ecatalog/ecoursedetail.htm?subject=BI&coursenumber=254&termcode=all - osu-ecampus-bi254.txt
  3. "Available via Ecampus" (line of the BI 254 entry) - https://catalog.oregonstate.edu/courses/bi/ - osu-catalog-bi.txt
  4. "All microcredentials are delivered online and some microcredentials may be offered on campus." - https://ecampus.oregonstate.edu/online-degrees/microcredentials/principles-of-human-anatomy-physiology/ - osu-ecampus-ap-micro.txt
  5. "All microcredential courses follow the same term schedule as on-campus courses and are not self-paced." - https://ecampus.oregonstate.edu/online-degrees/microcredentials/principles-of-human-anatomy-physiology/ - osu-ecampus-ap-micro.txt
  6. "BI 254 – Principles of Human Anatomy and Physiology (5)" - https://ecampus.oregonstate.edu/online-degrees/microcredentials/principles-of-human-anatomy-physiology/ - osu-ecampus-ap-micro.txt
  7. "Once you complete the microcredential in principles of human anatomy and physiology online, you can apply the 15 credits you earn directly toward Oregon State’s online bachelor’s degree in kinesiology." - https://ecampus.oregonstate.edu/online-degrees/microcredentials/principles-of-human-anatomy-physiology/ - osu-ecampus-ap-micro.txt
  8. "you can earn college credit without pursuing an OSU degree" - https://ecampus.oregonstate.edu/admissions/nondegree.htm - osu-ecampus-nondegree.txt
  9. "The three online courses in the human anatomy and physiology microcredential must be taken sequentially. BI 254 is only offered in fall term, BI 255 is only offered in winter term and BI 256 is only offered in spring term." - https://ecampus.oregonstate.edu/online-degrees/microcredentials/principles-of-human-anatomy-physiology/ - osu-ecampus-ap-micro.txt
  10. "Oregon State admits new students in each of our four quarterly terms." - https://ecampus.oregonstate.edu/admissions/nondegree.htm - osu-ecampus-nondegree.txt
  11. "Your application is considered complete only when Oregon State has received your online application and payment of the application fee." - https://ecampus.oregonstate.edu/admissions/nondegree.htm - osu-ecampus-nondegree.txt
  12. "Term              Final deadline   Classes start" - https://ecampus.oregonstate.edu/admissions/nondegree.htm - osu-ecampus-nondegree.txt
  13. "Fall 2027         Sept. 8          Sept. 29" - https://ecampus.oregonstate.edu/admissions/nondegree.htm - osu-ecampus-nondegree.txt
  14. "Individual BI 254 course data is not available at this time. Please check back later." - https://ecampus.oregonstate.edu/soc/ecatalog/ecoursedetail.htm?subject=BI&coursenumber=254&termcode=all - osu-ecampus-bi254.txt
  15. "Oregon State microcredentials consist of at least three courses and 8 credits that follow OSU’s quarterly term calendar." - https://ecampus.oregonstate.edu/online-degrees/microcredentials/principles-of-human-anatomy-physiology/ - osu-ecampus-ap-micro.txt
  16. "This course may be subject to Enforced Prerequisites that restrict registration into the course." - https://ecampus.oregonstate.edu/soc/ecatalog/ecoursedetail.htm?subject=BI&coursenumber=254&termcode=all - osu-ecampus-bi254.txt
  17. "First of a three-term series. Explores the fundamental concepts of biology as they apply to human anatomy and physiology and examines the structures, functions, and regulatory mechanisms involved in the skeletal, muscular and integumentary systems." - https://catalog.oregonstate.edu/courses/bi/ - osu-catalog-bi.txt
  18. "Second of a three-term series. Explores the structures, functions and regulatory mechanisms involved in the nervous, endocrine and reproductive systems." - https://catalog.oregonstate.edu/courses/bi/ - osu-catalog-bi.txt
  19. "Third of a three-term series. Explores the structures, functions, and regulatory mechanisms involved in the cardiovascular, respiratory, urinary and digestive systems." - https://catalog.oregonstate.edu/courses/bi/ - osu-catalog-bi.txt
  20. "Syllabus: Available in Canvas to students enrolled in this course." - https://ecampus.oregonstate.edu/soc/ecatalog/ecourselist.htm?subject=BI - osu-ecampus-bi-list.txt
  21. "Find textbooks for BI 254 at the OSU Beaver Store (current term only)." - https://ecampus.oregonstate.edu/soc/ecatalog/ecoursedetail.htm?subject=BI&coursenumber=254&termcode=all - osu-ecampus-bi254.txt
- Not found:
  - level;
  - next fall section;
  - tuition;
  - weeks and hours;
  - exam format;
  - syllabus document;
  - textbooks.

**Pages that could not be read (one request each, generic client curl/8.7.1, no browser identification, no headless browser, no archive copy)**

- courses.dce.harvard.edu, the Harvard course search: the detail page of BIOS E-65C (CRN 13387) answered HTTP 202 with an empty body. The E-163 registration button points to the same host; it was not requested.
- harvard.simplesyllabus.com, the syllabi of BIOS E-65c and BIOS E-163: HTTP 200, but the page builds its content with JavaScript and the HTML holds no syllabus. Its application script was downloaded once (harvard-syllabus-main.js); it shows only internal API paths, which were not used.
- learning-asu.simplesyllabus.com, the syllabus of Arizona State BIO 160: the same JavaScript shell (18,227 bytes, no text).
- apps.uoc.edu/PlaDocent, the UOC plan docente: HTTP 200, "JavaScript is required".
- www.queensu.ca/academic-calendar/search/?P=PHGY+215: HTTP 202 with an empty body.
- classes.usc.edu/term-20263/course/bme-511: HTTP 200, "This site requires JavaScript to function properly."
- extension.utexas.edu/courses: empty text. The static list extension.utexas.edu/all-courses was read instead.
- apps.ep.jhu.edu (an EN.585.601 syllabus URL surfaced in search) and ep.jhu.edu: not requested; both hosts are on the no-repeat list.
- harvard-hes-tuition.html in the index is a 404 from a URL I guessed. It is not cited.

**Doubts, each closed with the narrowest reading**

1. **Harvard tuition differs between two pages.** The Take a Course table prints "$540 per credit" undergraduate and "$860 per credit" graduate for 4-credit courses. The E-163 record prints $565 and $895 per credit. Each figure appears only in the ficha whose source prints it; they are not reconciled.
2. **E-65C has two Harvard descriptions** with different lists of systems. Both are quoted with their sources.
3. **E-163's school is reached by a chain, not named.** Its record names no school. I recorded two facts: the certificate the course may contribute to, and the institution the browser prints for that certificate. The Extension School's general rules appear under it, labeled as the school's rules. If that chain is not accepted, drop those lines.
4. **Johns Hopkins, international students.** The admission paragraph speaks of visa sponsorship and of applicants "physically present in the U.S."; the pages read do not say whether a resident abroad may enroll online as a special student. The catalogue does not print the modality of EN.585.601 in a given term.
5. **GMS 6440 syllabus names another course.** Its AI-use paragraph names "GMS6400C Distance Principles of Physiology" (evidence 37 of that ficha). That sentence was not used as evidence of level.
6. **Florida prints two non-degree caps.** The Medical Physiology certificate allows up to 4 credit hours. The listed programs, including the Medical Anatomy and Physiology certificate, allow up to 6 credit hours, and the apply page prints "- 6 credits". Both are quoted; they are not reconciled.
7. **Florida syllabus dates are past.** Their dated items run May to August 2026, and no current term dates were read.
8. **UC San Diego's "Enrollment is open to everyone" sentence** sits in the interest-list part of the registration policies page. It is quoted as printed.
9. **Oregon State BI 254 has no current section data.** Online proctored exams appear in the class notes of the BI 255 and BI 256 sections; they are not attributed to BI 254.
10. **The `writing` prose machinery was not applied.** The fichas follow the child state's form as kb records. The skill was read, but its prose steps (Spanish-English twins, provenance ledger, `audit.py`) were not applied, under coordinator ruling 17: fichas are kb material, and curated prose comes later with oracle. Recommendation: keep it that way for fichas.
11. **University labels in the headings are as the pages print them** ("Johns Hopkins", "UC San Diego", "UCLA").
12. **pandoc fetched embedded frames before I added `--sandbox`.** The first conversions ran without it, and pandoc fetched embedded iframes (googletagmanager.com, and one attempt to doubleclick.net that failed). No personal data was in those requests. All text copies were regenerated from the saved HTML with `--sandbox`; four changed (harvard-hes-international, harvard-hes-registration, harvard-hes-take-a-course, osu-ecampus-bi-list).

**In-scope courses found without a ficha**

- Johns Hopkins EN.585.602 Physiology for Applied Biomedical Engineering II, 3 credits, on the same catalogue page (jhu-ep-abe-courses.txt). It is the second course of the sequence.
- Harvard BIOS E-65d Clinical Anatomy and Physiology II: located only through kb/A1 and search results; not read.
- Arizona State BIO 160 Introduction to Anatomy and Physiology: asu-ulc-bio160.txt prints "4 credits", "On-demand or 16 weeks" and "$25 + $400". Its syllabus is unreadable (see above).
- UOC Fisiología: the degree memoria (uoc-memoria-gib.md) prints 6 ECTS, "Obligatorio", "Semestre 3o", "Modalidad Virtual". The plan docente is unreadable, and the pages read do not show whether it is open as an asignatura libre.
- Queen's PHGY 215: the calendar search was refused (HTTP 202, empty body).
- USC BME 511: the current schedule is a JavaScript page. Search located a Fall 2021 syllabus PDF, which was not downloaded.
- Florida GMS 6401, GMS 6419 and GMS 6479, other organ-system courses listed on the same certificate page.
- Outside scope, verified this session: Stanford Summer Session BIO 8S prints "In Person, 8 Weeks" (stanford-summer-bio8s.txt), and UT Austin University Extension's course list has no biology or physiology course (utexas-uex-all-courses.txt).
- MIT: no route with credit at a distance, per the kb/A1 locator; not re-read this session.

**Effects**

- Writes: only the child state and the scratchpad folder above (60 downloads, their text copies, `tools/fetch.sh`, `tools/quotes.tsv`, the `pdf2md` stdout and stderr). No Git operation, no product file, no change to the selector or the coordinator state.
- Skills: `continuity`, `pdf2md`, `code`, `bash`, `writing` and `python` were brought with the catalogue command, and all answered `unchanged`. I read `continuity` with references/coordination.md, `code` with all 22 cards, `bash`, `pdf2md` with the conversion section of cli.md, and `writing`. `python` was not used.
