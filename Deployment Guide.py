import datetime
import json
import io
from html import escape
from pathlib import Path
from typing import List, Dict, Any

import streamlit as st
from docx import Document
from docx.shared import Pt


def ensure_state() -> None:
    if "jar_ids" not in st.session_state:
        st.session_state.jar_ids = [1]
    if "next_jar_id" not in st.session_state:
        st.session_state.next_jar_id = 2


def ensure_yaml_state(i: int) -> None:
    key = f"yaml_count_{i}"
    if key not in st.session_state:
        st.session_state[key] = 1


def add_jar_row() -> None:
    jar_id = st.session_state.next_jar_id
    st.session_state.jar_ids.append(jar_id)
    st.session_state.next_jar_id += 1


def remove_jar_row() -> None:
    if len(st.session_state.jar_ids) > 1:
        st.session_state.jar_ids.pop()


def remove_jar_by_id(jar_id: int) -> None:
    if len(st.session_state.jar_ids) <= 1:
        return
    st.session_state.jar_ids = [jid for jid in st.session_state.jar_ids if jid != jar_id]


def add_yaml_row(i: int) -> None:
    st.session_state[f"yaml_count_{i}"] += 1


def remove_yaml_row(i: int) -> None:
    if st.session_state[f"yaml_count_{i}"] > 1:
        st.session_state[f"yaml_count_{i}"] -= 1


def clean(value: str) -> str:
    return (value or "").strip()


def load_footer_config(config_file: str = "footer_config.json") -> Dict[str, Any]:
    defaults: Dict[str, Any] = {
        "page_title": "Deployment Guide Project",
        "enabled": True,
        "header_enabled": True,
        "header_title": "Deployment Guide Project",
        "header_subtitle": "Deployment guide generator project created by PAYSYS DEVOPS.",
        "brand_name": "Deployment Automation",
        "tagline": "Reliable release and rollback support",
        "name": "Release Team",
        "position": "Production Support",
        "phone": "+92 000 000 0000",
        "email": "support@example.com",
        "address": "Your Office Address Here",
        "city": "City Name, Country",
        "accent_color": "#f2c200",
        "dark_color": "#1b1f2a",
        "background_color": "#ffffff",
    }

    path = Path(__file__).with_name(config_file)
    if not path.exists():
        return defaults

    try:
        file_data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(file_data, dict):
            return defaults
    except Exception:
        return defaults

    merged = defaults.copy()
    merged.update(file_data)
    return merged


def render_header(config: Dict[str, Any]) -> None:
    if not config.get("header_enabled", True):
        return

    header_title = escape(str(config.get("header_title", "Deployment Guide Generator")))
    header_subtitle = escape(str(config.get("header_subtitle", "")))
    brand_name = escape(str(config.get("brand_name", "")))
    accent = escape(str(config.get("accent_color", "#f2c200")))
    dark = escape(str(config.get("dark_color", "#1b1f2a")))
    bg = escape(str(config.get("background_color", "#ffffff")))

    st.markdown(
        f"""
        <style>
        .dg-header-wrap {{
            margin-bottom: 18px;
            border-radius: 14px;
            overflow: hidden;
            border: 1px solid #d7d7d7;
            box-shadow: 0 8px 24px rgba(0,0,0,0.08);
            background: {bg};
        }}
        .dg-header-band {{
            height: 12px;
            background: linear-gradient(90deg, {accent} 0%, {accent} 42%, {dark} 42%, {dark} 100%);
        }}
        .dg-header-main {{
            display: grid;
            grid-template-columns: 1.4fr 0.8fr;
            gap: 12px;
            padding: 18px 20px;
            align-items: center;
        }}
        .dg-header-title {{
            font-size: 2rem;
            font-weight: 800;
            line-height: 1.08;
            color: {dark};
            margin: 0;
        }}
        .dg-header-subtitle {{
            font-size: 0.95rem;
            color: #4b5563;
            margin-top: 6px;
        }}
        .dg-header-right {{
            text-align: right;
        }}
        .dg-header-brand {{
            font-size: 1.05rem;
            font-weight: 800;
            color: {dark};
            letter-spacing: 0.03em;
        }}
        .dg-header-bars {{
            display: inline-flex;
            gap: 5px;
            margin-top: 10px;
        }}
        .dg-header-bars span {{
            width: 16px;
            height: 8px;
            background: {accent};
            border-radius: 2px;
            display: inline-block;
        }}
        @media (max-width: 768px) {{
            .dg-header-main {{
                grid-template-columns: 1fr;
            }}
            .dg-header-right {{
                text-align: left;
            }}
            .dg-header-title {{
                font-size: 1.55rem;
            }}
        }}
        </style>
        <div class="dg-header-wrap">
            <div class="dg-header-band"></div>
            <div class="dg-header-main">
                <div>
                    <div class="dg-header-title">{header_title}</div>
                    <div class="dg-header-subtitle">{header_subtitle}</div>
                </div>
                <div class="dg-header-right">
                    <div class="dg-header-brand">{brand_name}</div>
                    <div class="dg-header-bars"><span></span><span></span><span></span><span></span></div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_footer(config: Dict[str, Any]) -> None:
    if not config.get("enabled", True):
        return

    brand_name = escape(str(config.get("brand_name", "")))
    tagline = escape(str(config.get("tagline", "")))
    name = escape(str(config.get("name", "")))
    position = escape(str(config.get("position", "")))
    phone = escape(str(config.get("phone", "")))
    email = escape(str(config.get("email", "")))
    address = escape(str(config.get("address", "")))
    city = escape(str(config.get("city", "")))
    copyright_text = escape(str(config.get("copyright_text", "")))
    accent = escape(str(config.get("accent_color", "#f2c200")))
    dark = escape(str(config.get("dark_color", "#1b1f2a")))
    bg = escape(str(config.get("background_color", "#ffffff")))

    st.markdown(
        f"""
        <style>
        .dg-footer-wrap {{
            margin-top: 28px;
            border-radius: 14px;
            overflow: hidden;
            border: 1px solid #d7d7d7;
            box-shadow: 0 8px 24px rgba(0,0,0,0.08);
            background: {bg};
        }}
        .dg-footer-main {{
            display: grid;
            grid-template-columns: 1.2fr 1fr;
            gap: 12px;
            padding: 16px 18px;
            align-items: center;
        }}
        .dg-left-title {{
            font-size: 1.2rem;
            font-weight: 700;
            line-height: 1.1;
            color: {dark};
            margin-bottom: 2px;
        }}
        .dg-left-sub {{
            font-size: 0.9rem;
            color: #4b5563;
            margin-bottom: 8px;
        }}
        .dg-detail {{
            font-size: 0.86rem;
            color: #2d3748;
            line-height: 1.5;
        }}
        .dg-right {{ text-align: right; }}
        .dg-brand {{
            font-size: 1.08rem;
            font-weight: 800;
            color: {dark};
            letter-spacing: 0.02em;
        }}
        .dg-tagline {{
            font-size: 0.78rem;
            color: #6b7280;
            margin-top: 2px;
        }}
        .dg-bars {{
            display: inline-flex;
            gap: 5px;
            margin-top: 10px;
        }}
        .dg-bars span {{
            width: 16px;
            height: 8px;
            background: {accent};
            border-radius: 2px;
            display: inline-block;
        }}
        .dg-band {{
            height: 12px;
            background: linear-gradient(90deg, {dark} 0%, {dark} 58%, {accent} 58%, {accent} 100%);
        }}
        .dg-copyright {{
            text-align: center;
            padding: 12px 18px 10px;
            font-size: 0.8rem;
            color: #666;
            border-top: 1px solid #e5e5e5;
            background: {bg};
        }}
        @media (max-width: 768px) {{
            .dg-footer-main {{
                grid-template-columns: 1fr;
                text-align: left;
            }}
            .dg-right {{ text-align: left; }}
        }}
        </style>
        <div class="dg-footer-wrap">
            <div class="dg-footer-main">
                <div>
                    <div class="dg-left-title">{name}</div>
                    <div class="dg-left-sub">{position}</div>
                    <div class="dg-detail">{phone}</div>
                    <div class="dg-detail">{email}</div>
                    <div class="dg-detail">{address}</div>
                    <div class="dg-detail">{city}</div>
                </div>
                <div class="dg-right">
                    <div class="dg-brand">{brand_name}</div>
                    <div class="dg-tagline">{tagline}</div>
                    <div class="dg-bars"><span></span><span></span><span></span><span></span></div>
                </div>
            </div>
            <div class="dg-band"></div>
            <div class="dg-copyright">{copyright_text}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def build_backup_command(jar: Dict[str, str]) -> str:
    if not jar.get("take_backup"):
        return ""

    jar_dir = jar.get("jar_dir", "")
    old_jar_name = clean(jar.get("old_jar_name", ""))
    if not old_jar_name:
        return ""

    backup_jar_name = clean(jar.get("backup_jar_name", "")) or clean(jar.get("new_jar_name", ""))
    if not backup_jar_name:
        today = datetime.date.today().isoformat()
        if "." in old_jar_name:
            stem, ext = old_jar_name.rsplit(".", 1)
            backup_jar_name = f"{stem}-bk-{today}.{ext}"
        else:
            backup_jar_name = f"{old_jar_name}-bk-{today}"

    old_path = f"{jar_dir.rstrip('/')}/{old_jar_name}" if jar_dir else old_jar_name
    backup_path = f"{jar_dir.rstrip('/')}/{backup_jar_name}" if jar_dir else backup_jar_name
    return f"mv {old_path} {backup_path}"


def build_jar_commands(jar: Dict[str, str]) -> List[str]:
    commands: List[str] = []
    jar_name = jar["jar_name"]
    jar_dir = jar["jar_dir"]
    owner = jar["owner"]
    group = jar["group"]

    full_jar_path = f"{jar_dir.rstrip('/')}/{jar_name}" if jar_dir else jar_name

    backup_cmd = build_backup_command(jar)
    if backup_cmd:
        commands.append(backup_cmd)

    if jar.get("copy_jar"):
        source_path = jar.get("source_path", "")
        if source_path and source_path != full_jar_path:
            commands.append(f"cp {source_path} {full_jar_path}")
        else:
            commands.append(f"# Copy jar to target path: {full_jar_path}")

    commands.append(f"chown {owner}:{group} {full_jar_path}")
    commands.append(f"chmod a+x {full_jar_path}")

    if jar["deploy_mode"] == "systemctl":
        commands.append("please cheange the Jar Name in systemctl file in below path:")
        commands.append("/etc/systemd/system/file-name")
    else:
        commands.append(f"ln -sfn {full_jar_path} /etc/init.d/{jar['link_name']}")

    return commands


def build_service_start_commands(jar: Dict[str, str], include_daemon_reload: bool = True) -> List[str]:
    commands: List[str] = []
    action = jar.get("service_action", "restart")
    if jar["deploy_mode"] == "systemctl":
        if include_daemon_reload:
            commands.append("systemctl daemon-reload")
        commands.append(f"systemctl {action} {jar['service_name']}")
    else:
        profile = clean(jar.get("spring_profile", ""))
        # Strip prefix if user accidentally included it in the field value
        for _prefix in ("--spring.profiles.active=", "--spring.profiles.active ="):
            if profile.startswith(_prefix):
                profile = profile[len(_prefix):]
                break
        if profile:
            commands.append(f"/etc/init.d/{jar['link_name']} {action} --spring.profiles.active={profile}")
        else:
            commands.append(f"/etc/init.d/{jar['link_name']} {action}")
    return commands


def generate_guide(data: Dict[str, object]) -> str:
    lines: List[str] = []
    today = datetime.date.today().isoformat()
    jars = data["jars"]

    lines.append("Document Revision History")
    lines.append("Jar Versions | Date | Author | Reviewer | Description")
    jar_version_line = ", ".join([j["jar_name"] for j in jars]) if jars else "N/A"
    lines.append(
        f"{jar_version_line} | {today} | {data['author']} | {data['reviewer']} | {data['change_description']}"
    )
    lines.append("")

    lines.append("1. Introduction")
    lines.append(str(data["introduction"]))
    lines.append("")

    lines.append("2. Deployment Overview")
    lines.append(f"Requested By: {data['requested_by']}")
    lines.append(f"Environment: {data['environment']}")
    lines.append(f"Server(s): {data['servers']}")
    lines.append("")

    lines.append("3. Prerequisites")
    lines.append("- Confirm backup/snapshot is complete.")
    lines.append("- Confirm deployment window is approved.")
    lines.append("- Confirm access to target servers and service controls.")
    lines.append("")

    lines.append("4. Application Changes")
    for idx, jar in enumerate(jars, start=1):
        lines.append(f"{idx}. Deploy {jar['jar_name']}")
        if jar["deploy_mode"] == "systemctl":
            lines.append(f"Stop: sudo systemctl stop {jar['service_name']}")
        else:
            lines.append(f"Stop: service {jar['link_name']} stop")
        lines.append(f"Path: {jar['jar_dir'] or '[jar deployment path]'}")
        if jar.get("yaml_file_name"):
            lines.append(f"YAML file: {jar['yaml_file_name']}")
        if jar.get("spring_profile"):
            lines.append(f"Spring profile: --spring.profiles.active={jar['spring_profile']}")
        backup_cmd = build_backup_command(jar)
        lines.append(f"Backup: {backup_cmd}" if backup_cmd else "Backup: Not required")
        lines.append("Commands:")
        for cmd in build_jar_commands(jar):
            lines.append(f"  {cmd}")
        lines.append("")

    lines.append("YAML Configuration Changes")
    has_yaml = any(jar.get("yaml_changes_required") for jar in jars)
    if not has_yaml:
        lines.append("- No YAML configuration changes required.")
    else:
        for jar in jars:
            if jar.get("yaml_changes_required") and jar.get("yaml_changes"):
                lines.append(f"JAR: {jar['jar_name']}")
                for idx2, yc in enumerate(jar["yaml_changes"], start=1):
                    lines.append(f"  TAG {idx2}:")
                    for row in (yc.get("yaml_text") or "[No YAML content provided]").splitlines():
                        lines.append(f"    {row}")
    lines.append("")

    lines.append("5. DB Query")
    lines.append(str(data["db_query_notes"]))
    lines.append("")

    lines.append("6. Service Start")
    daemon_reload_added = False
    for jar in jars:
        include_reload = jar["deploy_mode"] != "systemctl" or not daemon_reload_added
        for cmd in build_service_start_commands(jar, include_daemon_reload=include_reload):
            lines.append(cmd)
        if jar["deploy_mode"] == "systemctl":
            daemon_reload_added = True
    lines.append("")

    lines.append("7. Post-Deployment Checks")
    lines.append("- Validate service status and logs.")
    lines.append("- Execute smoke test / health endpoint verification.")
    lines.append("")

    lines.append("Support")
    lines.append("• Monitor system performance post-deployment in case of any issue please contact below person")
    lines.append("• Support persons:")
    lines.append(f"{data['support_person_1']} : {data['support_mobile_1']}")
    lines.append(f"{data['support_person_2']} : {data['support_mobile_2']}")

    return "\n".join(lines)


def build_docx_bytes(data: Dict[str, object]) -> bytes:
    doc = Document()
    jars = data["jars"]
    today = datetime.date.today().isoformat()
    jar_version_line = ", ".join([j["jar_name"] for j in jars]) if jars else "N/A"

    doc.add_heading("Deployment Guide", 0)

    doc.add_heading("Document Revision History", level=1)
    table = doc.add_table(rows=2, cols=5)
    table.style = "Table Grid"
    headers = ["Jar Versions", "Date", "Author", "Reviewer", "Description"]
    values = [jar_version_line, today, data["author"], data["reviewer"], data["change_description"]]
    for idx, header in enumerate(headers):
        table.rows[0].cells[idx].text = header
    for idx, value in enumerate(values):
        table.rows[1].cells[idx].text = str(value)

    doc.add_heading("1. Introduction", level=1)
    doc.add_paragraph(str(data["introduction"]))

    doc.add_heading("2. Deployment Overview", level=1)
    doc.add_paragraph(f"Requested By: {data['requested_by']}", style="List Bullet")
    doc.add_paragraph(f"Environment: {data['environment']}", style="List Bullet")
    doc.add_paragraph(f"Server(s): {data['servers']}", style="List Bullet")

    doc.add_heading("3. Prerequisites", level=1)
    doc.add_paragraph("Confirm backup/snapshot is complete.", style="List Bullet")
    doc.add_paragraph("Confirm deployment window is approved.", style="List Bullet")
    doc.add_paragraph("Confirm access to target servers and service controls.", style="List Bullet")

    doc.add_heading("4. Application Changes", level=1)
    for idx, jar in enumerate(jars, start=1):
        doc.add_heading(f"{idx}. Deploy {jar['jar_name']}", level=2)
        if jar["deploy_mode"] == "systemctl":
            doc.add_paragraph(f"Stop: sudo systemctl stop {jar['service_name']}", style="List Bullet")
        else:
            doc.add_paragraph(f"Stop: service {jar['link_name']} stop", style="List Bullet")
        doc.add_paragraph(f"Path: {jar['jar_dir'] or '[jar deployment path]'}", style="List Bullet")
        if jar.get("yaml_file_name"):
            doc.add_paragraph(f"YAML file: {jar['yaml_file_name']}", style="List Bullet")
        if jar.get("spring_profile"):
            doc.add_paragraph(
                f"Spring profile: --spring.profiles.active={jar['spring_profile']}",
                style="List Bullet",
            )
        backup_cmd = build_backup_command(jar)
        doc.add_paragraph(
            f"Backup: {backup_cmd}" if backup_cmd else "Backup: Not required",
            style="List Bullet",
        )
        doc.add_paragraph("Commands:", style="List Bullet")
        for cmd in build_jar_commands(jar):
            para = doc.add_paragraph(cmd)
            if para.runs:
                para.runs[0].font.name = "Courier New"
                para.runs[0].font.size = Pt(10)

    doc.add_heading("YAML Configuration Changes", level=1)
    has_yaml = any(jar.get("yaml_changes_required") for jar in jars)
    if not has_yaml:
        doc.add_paragraph("No YAML configuration changes required.", style="List Bullet")
    else:
        for jar in jars:
            if jar.get("yaml_changes_required") and jar.get("yaml_changes"):
                doc.add_paragraph(f"JAR: {jar['jar_name']}", style="Heading 2")
                for idx2, yc in enumerate(jar["yaml_changes"], start=1):
                    doc.add_paragraph(f"TAG {idx2}", style="List Bullet")
                    yaml_text = yc.get("yaml_text") or "[No YAML content provided]"
                    yaml_para = doc.add_paragraph(yaml_text)
                    if yaml_para.runs:
                        yaml_para.runs[0].font.name = "Courier New"
                        yaml_para.runs[0].font.size = Pt(10)
                    # Embed actual screenshot images into the document
                    for shot in (yc.get("screenshots") or []):
                        try:
                            img_bytes = io.BytesIO(shot.getvalue())
                            doc.add_picture(img_bytes, width=Pt(380))
                        except Exception:
                            doc.add_paragraph(
                                "[Image could not be embedded]",
                                style="List Bullet",
                            )

    doc.add_heading("5. DB Query", level=1)
    doc.add_paragraph(str(data["db_query_notes"]))

    doc.add_heading("6. Service Start", level=1)
    daemon_reload_added = False
    for jar in jars:
        include_reload = jar["deploy_mode"] != "systemctl" or not daemon_reload_added
        for cmd in build_service_start_commands(jar, include_daemon_reload=include_reload):
            doc.add_paragraph(cmd, style="List Bullet")
        if jar["deploy_mode"] == "systemctl":
            daemon_reload_added = True

    doc.add_heading("7. Post-Deployment Checks", level=1)
    doc.add_paragraph("Validate service status and logs.", style="List Bullet")
    doc.add_paragraph("Execute smoke test / health endpoint verification.", style="List Bullet")
    doc.add_paragraph("Confirm with production team before closure.", style="List Bullet")

    doc.add_heading("8. Revert Plan", level=1)
    doc.add_paragraph("If any issue is detected after deployment, follow the steps below to revert:", style="List Bullet")
    revert_daemon_reload_added = False
    for jar in jars:
        doc.add_heading(f"Revert: {jar['jar_name']}", level=2)

        # ── Stop command (correct for each deploy mode) ──────────
        doc.add_paragraph("Stop the service:", style="List Bullet")
        if jar["deploy_mode"] == "systemctl":
            stop_cmd = f"sudo systemctl stop {jar['service_name']}"
        else:
            stop_cmd = f"/etc/init.d/{jar['link_name']} stop"
        stop_para = doc.add_paragraph(stop_cmd)
        if stop_para.runs:
            stop_para.runs[0].font.name = "Courier New"
            stop_para.runs[0].font.size = Pt(10)

        # ── Restore: reverse backup move direction (backup → original) ────
        backup_cmd = build_backup_command(jar)
        if backup_cmd and backup_cmd.startswith("mv "):
            parts = backup_cmd[3:].split(" ", 1)
            if len(parts) == 2:
                original_path, backup_path = parts[0], parts[1]
                restore_cmd = f"mv {backup_path} {original_path}"
                doc.add_paragraph("Restore the backed-up jar:", style="List Bullet")
                restore_para = doc.add_paragraph(restore_cmd)
                if restore_para.runs:
                    restore_para.runs[0].font.name = "Courier New"
                    restore_para.runs[0].font.size = Pt(10)

                if jar["deploy_mode"] == "initd":
                    relink_cmd = f"ln -sfn {original_path} /etc/init.d/{jar['link_name']}"
                    relink_para = doc.add_paragraph(relink_cmd)
                    if relink_para.runs:
                        relink_para.runs[0].font.name = "Courier New"
                        relink_para.runs[0].font.size = Pt(10)

        if jar["deploy_mode"] == "systemctl":
            doc.add_paragraph(
                "Please change the revert jar file name in systemctl file below path:",
                style="List Bullet",
            )
            systemctl_path_para = doc.add_paragraph("/etc/systemd/system/file-name")
            if systemctl_path_para.runs:
                systemctl_path_para.runs[0].font.name = "Courier New"
                systemctl_path_para.runs[0].font.size = Pt(10)

        doc.add_paragraph("Revert YAML configuration to previous version if it was updated.", style="List Bullet")
        doc.add_paragraph("Restart the service:", style="List Bullet")
        include_reload = jar["deploy_mode"] != "systemctl" or not revert_daemon_reload_added
        for cmd in build_service_start_commands(jar, include_daemon_reload=include_reload):
            restart_para = doc.add_paragraph(cmd)
            if restart_para.runs:
                restart_para.runs[0].font.name = "Courier New"
                restart_para.runs[0].font.size = Pt(10)
        if jar["deploy_mode"] == "systemctl":
            revert_daemon_reload_added = True
        doc.add_paragraph("Validate service status and notify stakeholders.", style="List Bullet")

    doc.add_heading("Support", level=1)
    doc.add_paragraph(
        "Monitor system performance post-deployment in case of any issue please contact below person",
        style="List Bullet",
    )
    doc.add_paragraph("Support persons:", style="List Bullet")
    doc.add_paragraph(f"{data['support_person_1']} : {data['support_mobile_1']}")
    doc.add_paragraph(f"{data['support_person_2']} : {data['support_mobile_2']}")

    output = io.BytesIO()
    doc.save(output)
    return output.getvalue()


JAR_COLORS = ["#4a90d9", "#1abc9c", "#e67e22", "#8e44ad", "#e74c3c", "#f39c12"]


def jar_color(i: int) -> str:
    return JAR_COLORS[(i - 1) % len(JAR_COLORS)]


footer_config = load_footer_config()
st.set_page_config(page_title=str(footer_config.get("page_title", "Deployment Guide Project")), layout="wide")
ensure_state()

# Build per-jar CSS rules by stable jar id
_jar_css = ""
for _idx, _jar_id in enumerate(st.session_state.jar_ids, start=1):
    _c = jar_color(_idx)
    _jar_css += f"""
    /* Jar {_idx} — container border only */
    .st-key-jarbox_{_jar_id} [data-testid="stVerticalBlockBorderWrapper"] {{
        border: 2px solid {_c} !important;
        border-radius: 10px !important;
    }}"""

st.markdown(
    f"""
    <style>
    /* ── Main nav tab borders ──────────────────────────── */
    .stTabs [data-baseweb="tab-list"] {{ gap: 6px; }}
    .stTabs [data-baseweb="tab"] {{
        border: 1px solid var(--secondary-background-color);
        border-radius: 6px;
        background: var(--secondary-background-color);
        color: var(--text-color);
        padding: 4px 14px;
    }}
    .stTabs [aria-selected="true"] {{
        border: 2px solid var(--primary-color);
        background: var(--secondary-background-color);
        color: var(--text-color);
    }}
    /* ── Professional buttons ───────────────────────────── */
    div[data-testid="stButton"] > button {{
        border-radius: 6px;
        border: 1px solid #666;
        padding: 0.35rem 1.1rem;
        font-size: 0.85rem;
        font-weight: 500;
        min-width: 110px;
        width: auto !important;
    }}
    div[data-testid="stButton"] > button:hover {{
        border-color: #aaa;
        opacity: 0.9;
    }}
    /* Keep button columns tight */
    div[data-testid="column"]:has(> div[data-testid="stButton"]) {{
        flex: 0 0 auto !important;
        width: auto !important;
        min-width: 0 !important;
        padding-right: 6px !important;
    }}
    /* ── Per-jar container border colours ──────────────── */
    {_jar_css}
    </style>
    """,
    unsafe_allow_html=True,
)

render_header(footer_config)

jars: List[Dict[str, object]] = []

main_tab1, main_tab2, main_tab3 = st.tabs(["Request Details", "Jar Details", "Preview & Download"])

with main_tab1:
    c1, c2, c3 = st.columns(3)
    requested_by = c1.text_input("Requested By", placeholder="Name / Team")
    environment = c2.selectbox("Environment", ["Production", "UAT", "QA", "Staging", "Other"])
    servers = c3.text_input("Target Server(s)", placeholder="prod-app-01, prod-app-02")

    c4, c5 = st.columns(2)
    author = c4.text_input("Author", placeholder="Deployment Owner")
    reviewer = c5.text_input("Reviewer", placeholder="Approver")

    change_description = st.text_area(
        "Patch/Change Description",
        height=80,
        placeholder="This patch addresses issues related to...",
    )
    introduction = st.text_area(
        "Introduction",
        height=90,
        placeholder="This deployment includes approved application and configuration updates.",
    )
    db_query_notes = st.text_area(
        "DB Query Notes",
        height=80,
        placeholder="Please execute the query attached in the DB scripts file.",
    )

    c6, c7 = st.columns(2)
    support_person_1 = c6.text_input("Support Person 1 Name", placeholder="Enter Name Here")
    support_person_2 = c7.text_input("Support Person 2 Name", placeholder="Enter Name Here")

    c8, c9 = st.columns(2)
    support_mobile_1 = c8.text_input("Support Person 1 Mobile", placeholder="Enter Mobile Number Here")
    support_mobile_2 = c9.text_input("Support Person 2 Mobile", placeholder="Enter Mobile Number Here")

with main_tab2:
    _bc1, _bc2 = st.columns([2, 10])
    with _bc1:
        st.button("➕ Add Jar", on_click=add_jar_row)
    with _bc2:
        open_jar_count = len(st.session_state.jar_ids)
        jar_name_badges: List[str] = []
        for idx, jar_id in enumerate(st.session_state.jar_ids, start=1):
            jar_name = clean(st.session_state.get(f"jar_name_{jar_id}", ""))
            color = jar_color(idx)
            display_name = escape(jar_name) if jar_name else f"Jar #{idx}"
            jar_name_badges.append(
                f"<span style='color:{color}; font-weight:700;'>{display_name}</span>"
            )

        if jar_name_badges:
            st.markdown(
                "<div style='font-size:1.05rem; margin-top:2px;'>"
                f"Total Jars Open: {open_jar_count}"
                "<span style='padding:0 10px; color:#666;'>|</span>"
                "Jar Details: "
                + "<span style='font-weight:500;'>" + " | ".join(jar_name_badges) + "</span>"
                + "</div>",
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                "<div style='font-size:1.05rem; margin-top:2px;'>"
                f"Total Jars Open: {open_jar_count}"
                "<span style='padding:0 10px; color:#666;'>|</span>"
                "Jar Details: Names not entered yet"
                "</div>",
                unsafe_allow_html=True,
            )

    for i, jar_id in enumerate(st.session_state.jar_ids, start=1):
        ensure_yaml_state(jar_id)
        _color = jar_color(i)
        with st.container(border=True, key=f"jarbox_{jar_id}"):
            _h1, _h2 = st.columns([9, 2])
            with _h1:
                st.markdown(
                    f"<div style='border-left:4px solid {_color}; padding:4px 10px; "
                    f"border-radius:4px; margin-bottom:8px;'>"
                    f"<span style='font-size:1rem; font-weight:700; color:{_color};'>"
                    f"Jar #{i}</span></div>",
                    unsafe_allow_html=True,
                )
            with _h2:
                st.button("Remove This Jar", key=f"remove_jar_{jar_id}", on_click=remove_jar_by_id, args=(jar_id,))
            tab_a, tab_b, tab_c = st.tabs([f"Jar {i} - Core", f"Jar {i} - Service", f"Jar {i} - YAML"])

        with tab_a:
            c1, c2, c3 = st.columns(3)
            jar_name = c1.text_input("Jar File Name", key=f"jar_name_{jar_id}", placeholder="abc-0.0.1.jar")
            jar_dir = c2.text_input("Jar Deployment Path", key=f"jar_dir_{jar_id}", placeholder="/app/jars")
            copy_jar = c3.checkbox("Copy Jar During Deployment", key=f"copy_jar_{jar_id}", value=True)

            c4, c5, c6 = st.columns(3)
            owner = c4.text_input("Owner", key=f"owner_{jar_id}", value="root")
            group = c5.text_input("Group", key=f"group_{jar_id}", value="root")
            service_action = c6.radio("Service Action", ["start", "restart"], key=f"service_action_{jar_id}", horizontal=True)

            c7, c8 = st.columns(2)
            take_backup = c7.checkbox("Take backup", key=f"take_backup_{jar_id}", value=True)
            spring_profile = c8.text_input("Spring Profile (Optional)", key=f"spring_profile_{jar_id}", placeholder="sql or bank")

            old_jar_name = ""
            backup_jar_name = ""
            if take_backup:
                c9, c10 = st.columns(2)
                old_jar_name = c9.text_input("Old Jar Name", key=f"old_jar_name_{jar_id}", placeholder="abc-old.jar")
                backup_jar_name = c10.text_input("Backup Jar Name", key=f"backup_jar_name_{jar_id}", placeholder="abc-bk.jar")

            source_path = ""
            if copy_jar:
                source_path = st.text_input(
                    "Source Artifact Path",
                    key=f"source_path_{jar_id}",
                    placeholder="/tmp/builds/abc-0.0.1.jar",
                )

        with tab_b:
            deploy_mode_label = st.radio(
                "Deployment Option",
                ["systemctl Service", "/etc/init.d Link"],
                key=f"deploy_mode_label_{jar_id}",
                horizontal=True,
            )

            service_name = ""
            service_file = ""
            link_name = ""
            if deploy_mode_label == "systemctl Service":
                c11, c12 = st.columns(2)
                service_name = c11.text_input(
                    "systemctl Service Name",
                    key=f"service_name_{jar_id}",
                    placeholder="abc-service",
                )
                service_file = c12.text_input(
                    "systemctl Unit File Path (Optional)",
                    key=f"service_file_{jar_id}",
                    placeholder="/tmp/builds/abc-service.service",
                )
                deploy_mode = "systemctl"
            else:
                link_name = st.text_input("init.d Link Name", key=f"link_name_{jar_id}", placeholder="abc-service")
                deploy_mode = "initd"

        # ── YAML tab ──────────────────────────────────────────────
        yaml_changes_required = False
        jar_yaml_changes: List[Dict[str, str]] = []
        with tab_c:
            yaml_file_name = st.text_input(
                "YAML File Name (Optional)",
                key=f"yaml_file_name_{jar_id}",
                placeholder="application-sql.yml / application-bank.yml",
            )
            yaml_changes_required = st.checkbox(
                f"YAML changes required for Jar #{i}?",
                key=f"yaml_req_{jar_id}",
                value=False,
            )
            if yaml_changes_required:
                _yc1, _yc2, _yc3 = st.columns([2, 2, 8])
                with _yc1:
                    st.button("➕ Add YAML", key=f"add_yaml_{jar_id}", on_click=add_yaml_row, args=(jar_id,))
                with _yc2:
                    st.button("➖ Remove YAML", key=f"rem_yaml_{jar_id}", on_click=remove_yaml_row, args=(jar_id,))
                for j in range(1, st.session_state[f"yaml_count_{jar_id}"] + 1):
                    st.markdown(f"**YAML Change #{j}**")
                    yaml_text = st.text_area(
                        "Paste YAML Tag / Content",
                        key=f"yaml_text_{jar_id}_{j}",
                        height=140,
                        placeholder="example:\n  key: value\n  nested:\n    sub_key: value",
                    )
                    screenshots = st.file_uploader(
                        "Upload Screenshot(s)",
                        type=["png", "jpg", "jpeg", "webp"],
                        accept_multiple_files=True,
                        key=f"yaml_screenshots_{jar_id}_{j}",
                    )
                    screenshot_names = [f.name for f in screenshots] if screenshots else []
                    if screenshots:
                        cols = st.columns(min(len(screenshots), 3))
                        for idx_s, shot in enumerate(screenshots):
                            with cols[idx_s % 3]:
                                st.image(shot, caption=shot.name, use_container_width=True)
                    jar_yaml_changes.append({
                        "yaml_text": clean(yaml_text),
                        "screenshot_names": screenshot_names,
                        "screenshots": screenshots or [],
                    })

        jars.append(
            {
                "jar_name": clean(jar_name),
                "jar_dir": clean(jar_dir),
                "copy_jar": copy_jar,
                "source_path": clean(source_path),
                "owner": clean(owner) or "root",
                "group": clean(group) or "root",
                "service_action": clean(service_action) or "restart",
                "take_backup": take_backup,
                "old_jar_name": clean(old_jar_name),
                "backup_jar_name": clean(backup_jar_name),
                "yaml_file_name": clean(yaml_file_name) if yaml_changes_required else "",
                "spring_profile": clean(spring_profile),
                "deploy_mode": deploy_mode,
                "service_name": clean(service_name) or "app-service",
                "service_file": clean(service_file),
                "link_name": clean(link_name) or "app-service",
                "yaml_changes_required": yaml_changes_required and bool(jar_yaml_changes),
                "yaml_changes": [yc for yc in jar_yaml_changes if yc.get("yaml_text") or yc.get("screenshots")],
            }
        )

valid_jars = [j for j in jars if j["jar_name"]]
guide_data = {
    "requested_by": clean(requested_by) or "N/A",
    "environment": clean(environment) or "N/A",
    "servers": clean(servers) or "N/A",
    "author": clean(author) or "N/A",
    "reviewer": clean(reviewer) or "N/A",
    "change_description": clean(change_description) or "N/A",
    "introduction": clean(introduction) or "Deployment update document.",
    "db_query_notes": clean(db_query_notes) or "No DB query.",
    "support_person_1": clean(support_person_1) or "N/A",
    "support_person_2": clean(support_person_2) or "N/A",
    "support_mobile_1": clean(support_mobile_1) or "N/A",
    "support_mobile_2": clean(support_mobile_2) or "N/A",
    "jars": valid_jars,
}

generated_guide = generate_guide(guide_data)

with main_tab3:
    if not valid_jars:
        st.warning("Add at least one jar file name in Jar Details.")

    st.info("Important Note:\nPlease enter the deployment guide name to enable the download button.")

    guide_name = st.text_input("Deployment Guide Name", placeholder="Enter your deployment guide name here")
    if clean(guide_name) and valid_jars:
        date_suffix = datetime.date.today().isoformat()
        txt_filename = f"{clean(guide_name)}_{date_suffix}.txt"
        docx_filename = f"{clean(guide_name)}_{date_suffix}.docx"
        docx_bytes = build_docx_bytes(guide_data)

        st.download_button(
            label="Download Guide (.txt)",
            data=generated_guide,
            file_name=txt_filename,
            mime="text/plain",
        )
        st.download_button(
            label="Download Guide (.docx)",
            data=docx_bytes,
            file_name=docx_filename,
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        )

render_footer(footer_config)
