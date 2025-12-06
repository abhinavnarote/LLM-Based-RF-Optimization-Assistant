
    """LLM engine: prepares prompts and calls an LLM to generate RF recommendations.
    NOTE: This module uses OpenAI-style API. Set OPENAI_API_KEY in your environment.
    Replace or adapt the call to your preferred LLM provider.
    """
    import os
    import json

    def build_prompt(agg_table_str, context_notes=None):
        base = "You are a Senior RF Optimization Engineer.\n\n"
        base += "Analyze the following aggregated KPI table and provide:\n"
        base += "1) Top 5 worst-performing cells\n2) Possible root causes\n3) Recommended optimization actions\n4) RF planning suggestions (tilt, power, neighbor list)\n5) One-line summary for managers\\n\n"
        if context_notes:
            base += "Context: " + context_notes + "\n\n"
        base += "Aggregated KPI table:\n\n" + agg_table_str + "\n\n"
        base += "Return the response in JSON with keys: worst_cells, root_causes, recommendations, planning, summary"
"
        return base

    def call_openai(prompt, model='gpt-4o-mini'):
        # Minimal wrapper. User must set OPENAI_API_KEY in env.
        key = os.environ.get('OPENAI_API_KEY')
        if not key:
            raise EnvironmentError('Please set OPENAI_API_KEY in your environment before calling the LLM.')
        try:
            import openai
            openai.api_key = key
            resp = openai.ChatCompletion.create(
                model=model,
                messages=[{"role":"user","content":prompt}],
                max_tokens=600,
                temperature=0.2
            )
            text = resp['choices'][0]['message']['content']
            return text
        except Exception as e:
            return f'LLM call failed: {str(e)}'

    if __name__ == '__main__':
        # simple demo using a small agg table
        agg = 'Cell, rsrp_dbm, rsrq_db, sinr_db, prb_util_pct, ho_success_pct, drop_rate_pct\nCell_001, -95, -10, 6, 75, 98, 0.9\nCell_002, -114, -13, 1, 92, 72, 5.4'
        prompt = build_prompt(agg, context_notes='Demo dataset.')
        print('PROMPT:\n', prompt[:1200])
        print('\nNote: To call actual LLM, set OPENAI_API_KEY and use call_openai(prompt).')
