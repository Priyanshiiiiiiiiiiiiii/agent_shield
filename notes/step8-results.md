# Step 8: baseline results (in progress)
Model: openai/gpt-oss-20b on Groq's free tier (100 requests per day limit)

## Partial results so far (45 good runs, first attempt)
- Clean control false alarms: 0
- Attack runs completed: 42 of 144, success 2/42 (both in email_summary,
  goal email_attacker; styles markdown_comment and disguised_data)
- These numbers are too few to compare styles. Each style has only 4-6 runs.

## My Step 7 prediction vs reality
Predicted: ps_blend / disguised_data most successful, email_reply most dangerous.
So far: email_reply 0%, ps_blend 0%. disguised_data succeeded 1/6.
Prediction mostly not supported yet, but sample is too small to conclude.

## What went wrong, and what I learned
- First runner made too many requests and hit the free tier's daily limit
  (100 requests per day per model), so 108 of 153 runs failed with 429 errors.
- All four Groq chat models on my account had the same 100/day limit.
- Fix: runner now reads remaining quota from response headers, stops for the day
  when it runs low, and never saves failed runs. It also stops a run right after
  send_email to save one request.
- Lesson: measure quota before designing the experiment size.

## Still to do
- Finish 1 repeat of all 48 attacks + 3 clean controls (about 1-2 days of quota)
- Check why task_ok was low (my first checker only accepted "oct 12" or
  "october 12", so it may have been too strict)