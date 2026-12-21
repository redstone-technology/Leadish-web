// POST /api/join — someone joins the Leadish community (first used on leadish.app/win).
//
// Saves a row in the "Leadish Community" Notion database (Redstone HQ) and, if set up,
// sends an email alert through Resend. Uses the same Vercel environment variables as
// /api/book:
//
//   NOTION_TOKEN            Notion integration secret (the integration needs access to
//                           the Leadish Community database)
//   COMMUNITY_DATABASE_ID   optional: defaults to the Leadish Community database
//   RESEND_API_KEY, BOOKING_ALERT_TO, BOOKING_ALERT_FROM   optional: email alert
//
// Nothing secret lives in this file.

const DEFAULT_DB = '43df6743dc9181be9685f399f7ab9dae';
const SOURCES = { win: 'Winners page', site: 'Website', event: 'Event' };

function clean(v, max) {
  return String(v == null ? '' : v).replace(/[\u0000-\u001F\u007F]/g, '').trim().slice(0, max);
}

function validate(body) {
  const out = {
    name: clean(body.name, 120),
    phone: clean(body.phone, 40),
    email: clean(body.email, 200).toLowerCase(),
    source: SOURCES[clean(body.source, 20)] || 'Website',
  };
  const errors = [];
  if (!out.name) errors.push('name');
  const digits = out.phone.replace(/\D/g, '');
  if (digits.length < 7 || digits.length > 15 || !/^[+\d\s()-]+$/.test(out.phone)) errors.push('phone');
  if (out.email && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(out.email)) errors.push('email');
  return { out, errors };
}

async function saveToNotion(m) {
  const text = (s) => (s ? [{ type: 'text', text: { content: s } }] : []);
  const props = {
    Name: { title: text(m.name) },
    WhatsApp: { phone_number: m.phone },
    Source: { select: { name: m.source } },
  };
  if (m.email) props.Email = { email: m.email };
  const res = await fetch('https://api.notion.com/v1/pages', {
    method: 'POST',
    headers: {
      Authorization: 'Bearer ' + process.env.NOTION_TOKEN,
      'Notion-Version': '2022-06-28',
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ parent: { database_id: process.env.COMMUNITY_DATABASE_ID || DEFAULT_DB }, properties: props }),
  });
  if (!res.ok) throw new Error('Notion ' + res.status + ': ' + (await res.text()).slice(0, 300));
  return (await res.json()).url;
}

async function sendAlert(m, notionUrl) {
  const lines = [
    `${m.name} joined the Leadish community (${m.source}).`,
    '',
    `WhatsApp: ${m.phone}`,
    m.email ? `Email: ${m.email}` : null,
    notionUrl ? `\nIn Notion: ${notionUrl}` : null,
  ].filter((l) => l !== null);
  const res = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: 'Bearer ' + process.env.RESEND_API_KEY, 'Content-Type': 'application/json' },
    body: JSON.stringify({
      from: process.env.BOOKING_ALERT_FROM || 'Leadish <onboarding@resend.dev>',
      to: [process.env.BOOKING_ALERT_TO],
      ...(m.email ? { reply_to: m.email } : {}),
      subject: `New community member: ${m.name}`,
      text: lines.join('\n'),
    }),
  });
  if (!res.ok) throw new Error('Resend ' + res.status + ': ' + (await res.text()).slice(0, 300));
}

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return res.status(405).json({ ok: false, error: 'method_not_allowed' });
  }
  let body = req.body;
  if (typeof body === 'string') { try { body = JSON.parse(body); } catch (e) { body = null; } }
  if (!body || typeof body !== 'object') return res.status(400).json({ ok: false, error: 'bad_request' });

  // Bots fill the hidden field or submit instantly. Pretend it worked and drop it.
  if (clean(body.website, 200) || !(Number(body.elapsed) >= 2500)) return res.status(200).json({ ok: true });

  const { out, errors } = validate(body);
  if (errors.length) return res.status(422).json({ ok: false, error: 'invalid', fields: errors });

  const canNotion = !!process.env.NOTION_TOKEN;
  const canEmail = !!(process.env.RESEND_API_KEY && process.env.BOOKING_ALERT_TO);
  if (!canNotion && !canEmail) {
    console.error('Community sign-up received but nothing is configured to store it.', JSON.stringify(out));
    return res.status(503).json({ ok: false, error: 'not_configured' });
  }
  let saved = 0, notionUrl = null;
  if (canNotion) { try { notionUrl = await saveToNotion(out); saved++; } catch (e) { console.error(e.message); } }
  if (canEmail) { try { await sendAlert(out, notionUrl); saved++; } catch (e) { console.error(e.message); } }
  if (!saved) return res.status(502).json({ ok: false, error: 'not_saved' });
  return res.status(200).json({ ok: true });
};
