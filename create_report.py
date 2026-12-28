from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
)
from reportlab.pdfbase.pdfmetrics import stringWidth

OUTPUT = "Security-Assessment-Report.pdf"

doc = SimpleDocTemplate(
    OUTPUT, pagesize=A4,
    rightMargin=15*mm, leftMargin=15*mm,
    topMargin=16*mm, bottomMargin=17*mm
)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="CoverTitle", parent=styles["Title"],
    fontSize=23, leading=29, alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"), spaceAfter=15
))
styles.add(ParagraphStyle(
    name="SectionX", parent=styles["Heading2"],
    fontSize=14, leading=18, textColor=colors.HexColor("#17365D"),
    spaceBefore=7, spaceAfter=6
))
styles.add(ParagraphStyle(
    name="SubX", parent=styles["Heading3"],
    fontSize=10.5, leading=13, textColor=colors.HexColor("#24527A"),
    spaceBefore=5, spaceAfter=3
))
styles.add(ParagraphStyle(
    name="BodyX", parent=styles["BodyText"],
    fontSize=8.7, leading=12, spaceAfter=5
))
styles.add(ParagraphStyle(
    name="SmallX", parent=styles["BodyText"],
    fontSize=7.2, leading=9
))
styles.add(ParagraphStyle(
    name="CenterX", parent=styles["BodyText"],
    alignment=TA_CENTER, fontSize=10, leading=15
))
styles.add(ParagraphStyle(
    name="TableX", parent=styles["BodyText"],
    fontSize=7.1, leading=8.5
))

story = []

def P(text, style="BodyX"):
    return Paragraph(text, styles[style])

def heading(text):
    story.append(P(text, "SectionX"))

def bullet(text):
    story.append(P("&bull; " + text, "BodyX"))

def make_table(rows, widths, font=7.1):
    data = []
    for row in rows:
        data.append([
            Paragraph(str(cell), styles["TableX"]) for cell in row
        ])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#17365D")),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), 0.35, colors.HexColor("#AAB7C4")),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("ROWBACKGROUNDS", (0,1), (-1,-1),
         [colors.white, colors.HexColor("#F0F4F8")]),
        ("LEFTPADDING", (0,0), (-1,-1), 4),
        ("RIGHTPADDING", (0,0), (-1,-1), 4),
        ("TOPPADDING", (0,0), (-1,-1), 4),
        ("BOTTOMPADDING", (0,0), (-1,-1), 4),
    ]))
    return t

def footer(canvas, document):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#64748B"))
    canvas.drawString(15*mm, 9*mm, "EWB AI-Powered Cybersecurity Internship - Batch 4")
    canvas.drawRightString(A4[0]-15*mm, 9*mm, f"Page {document.page}")
    canvas.restoreState()

# PAGE 1 - COVER AND EXECUTIVE SUMMARY
story.append(Spacer(1, 22*mm))
story.append(P("CYBERSECURITY<br/>SECURITY ASSESSMENT", "CoverTitle"))
story.append(P("Mini Project Report", "CenterX"))
story.append(Spacer(1, 8*mm))
story.append(P(
    "<b>Security Assessment Using Kali Linux and Metasploitable 2</b>",
    "CenterX"
))
story.append(Spacer(1, 15*mm))
cover = [
    ["Submitted by", "Mohit Dinesh Sonawane"],
    ["Internship", "EWB AI-Powered Cybersecurity Internship"],
    ["Batch", "4"],
    ["Target system", "Metasploitable 2 - 192.168.56.102"],
    ["Lab network", "192.168.56.0/24"],
    ["Submission date", "29 December 2026"],
]
story.append(make_table([["DETAIL", "INFORMATION"]] + cover, [48*mm, 105*mm]))
story.append(Spacer(1, 12*mm))
heading("Executive Summary")
story.append(P(
    "This project assessed an intentionally vulnerable Metasploitable 2 virtual "
    "machine using Kali Linux in an isolated VirtualBox lab. Network discovery, "
    "port scanning and service identification were performed to understand the "
    "target's exposed services. Selected checks identified issues including "
    "anonymous FTP access, legacy SMBv1, disabled SMB signing and outdated web "
    "software. Additional checks examined NFS, Telnet, VNC and web server "
    "configuration. Findings are documented with recommended security "
    "improvements. No exploitation or unauthorized access was performed."
))
heading("Project Objectives")
bullet("Discover active systems in the authorized lab network.")
bullet("Identify open TCP ports and running services.")
bullet("Review selected service configurations for security weaknesses.")
bullet("Record evidence, assess preliminary risk and recommend remediation.")

story.append(PageBreak())

# PAGE 2 - SCOPE AND METHODOLOGY
heading("1. Scope, Environment and Rules")
story.append(P(
    "The assessment was limited to the student's own intentionally vulnerable "
    "Metasploitable 2 virtual machine. The target was 192.168.56.102 and the "
    "isolated host-only lab network was 192.168.56.0/24. Kali Linux used "
    "192.168.56.103 on the host-only interface. VirtualBox was used to run "
    "both virtual machines."
))
story.append(P(
    "<b>Authorized scope:</b> discovery and security checks against "
    "192.168.56.102 only. Passive reconnaissance of nmap.org used public "
    "information sources and did not involve active scanning of that website."
))
story.append(P(
    "<b>Out of scope:</b> scanning public websites, college or home networks, "
    "other people's devices, password guessing, exploitation, persistence "
    "and data extraction. Findings were documented without attempting to "
    "break into the target."
))
heading("2. Methodology")
story.append(make_table([
    ["Stage", "Activity", "Purpose"],
    ["Lab setup", "VirtualBox network configuration", "Create isolated test environment"],
    ["Passive recon", "WHOIS, DNS, search engine and certificate records", "Collect public domain information"],
    ["Host discovery", "Nmap ping scan", "Identify live lab hosts"],
    ["Port discovery", "Nmap quick and full TCP scans", "Identify exposed ports"],
    ["Service review", "Nmap version and default scripts", "Identify service details and configurations"],
    ["Web review", "WhatWeb, Nikto and HTTP headers", "Review web technologies and visible issues"],
    ["Reporting", "Evidence review and risk prioritization", "Document observations and mitigations"],
], [28*mm, 69*mm, 56*mm]))
heading("3. Tools Used")
story.append(P(
    "Kali Linux, Oracle VirtualBox, WHOIS, dig, nslookup, web browser, "
    "crt.sh, Google search, Nmap, WhatWeb, Nikto and cURL/HTTP header inspection."
))
heading("4. Passive Reconnaissance - nmap.org")
story.append(P(
    "The guide's passive reconnaissance exercise used publicly available "
    "records for nmap.org. These observations are separate from the lab "
    "target and are not vulnerability findings about the target VM."
))
story.append(make_table([
    ["Record", "Observed result"],
    ["Registrar", "Dynadot Inc."],
    ["DNS A record", "50.116.1.184"],
    ["Mail records", "Google mail servers appeared in MX records."],
    ["Name servers", "ns1.linode.com through ns5.linode.com"],
    ["Certificate transparency", "crt.sh showed nmap.org and names including issues.nmap.org, svn.nmap.org and www.nmap.org."],
], [43*mm, 110*mm]))
story.append(P(
    "These records provide domain and infrastructure context. They do not "
    "establish that any system is vulnerable."
))

story.append(PageBreak())

# PAGE 3 - PORT INVENTORY
heading("5. Open TCP Port Inventory")
story.append(P(
    "A full TCP SYN scan using Nmap -sS -p- identified 30 open TCP ports "
    "on 192.168.56.102. Service/version details below are included only "
    "where supported by the service scan, default scripts or challenge checks. "
    "Other ports are marked as not identified by the recorded version scan."
))
ports = [
    ["Port", "Service / version observed"],
    ["21/tcp", "FTP - vsftpd 2.3.4"],
    ["22/tcp", "SSH - OpenSSH 4.7p1 Debian 8ubuntu1"],
    ["23/tcp", "Telnet - Linux telnetd"],
    ["25/tcp", "SMTP - Postfix smtpd"],
    ["53/tcp", "DNS - ISC BIND 9.4.2"],
    ["80/tcp", "HTTP - Apache 2.2.8 (Ubuntu), DAV/2"],
    ["111/tcp", "rpcbind 2"],
    ["139/tcp", "NetBIOS-SSN - Samba 3.X-4.X"],
    ["445/tcp", "SMB - Samba 3.0.20-Debian"],
    ["512/tcp", "exec - netkit-rsh rexecd"],
    ["513/tcp", "login - rlogind"],
    ["514/tcp", "shell - Netkit rshd"],
    ["1099/tcp", "Java RMI - GNU Classpath grmiregistry"],
    ["1524/tcp", "Bindshell service banner"],
    ["2049/tcp", "NFS 2-4"],
    ["2121/tcp", "FTP - ProFTPD 1.3.1"],
    ["3306/tcp", "MySQL 5.0.51a"],
    ["3632/tcp", "Open; version not identified in recorded version scan"],
    ["5432/tcp", "PostgreSQL 8.3.0-8.3.7"],
    ["5900/tcp", "VNC protocol 3.3"],
    ["6000/tcp", "X11; access denied"],
    ["6667/tcp", "IRC - UnrealIRCd"],
    ["6697/tcp", "Open; version not identified in recorded version scan"],
    ["8009/tcp", "AJP13 - Apache JServ"],
    ["8180/tcp", "HTTP - Apache Tomcat/Coyote JSP engine 1.1"],
    ["8787/tcp", "Open; version not identified in recorded version scan"],
    ["39435/tcp", "Open; version not identified in recorded version scan"],
    ["48741/tcp", "Open; version not identified in recorded version scan"],
    ["54170/tcp", "Open; version not identified in recorded version scan"],
    ["60592/tcp", "Open; version not identified in recorded version scan"],
]
story.append(make_table(ports, [25*mm, 128*mm]))
story.append(Spacer(1, 5))
story.append(P(
    "The full scan reported 30 open and 65,505 closed TCP ports. An open port "
    "indicates a listening service; it does not by itself prove a vulnerability."
))

story.append(PageBreak())

# PAGE 4 - SERVICE FINDINGS
heading("6. Security Findings")
story.append(P(
    "The following findings are based on recorded scan output. Risk levels "
    "are preliminary assessments for this lab and depend on exposure, "
    "configuration and potential impact."
))
heading("6.1 Anonymous FTP Access")
story.append(P(
    "<b>Evidence:</b> Nmap ftp-anon reported that anonymous FTP login was "
    "allowed (FTP code 230) on port 21. The service scan identified vsftpd "
    "2.3.4. The default scripts also reported that FTP control/data connections "
    "were not encrypted.<br/><b>Risk:</b> High preliminary. Anonymous access "
    "may expose files to unauthenticated users; the scan does not prove write "
    "access or access to sensitive data.<br/><b>Recommendation:</b> Disable "
    "anonymous access unless required, restrict permitted users and use "
    "SFTP or properly configured FTPS."
))
heading("6.2 Legacy SSH Algorithms")
story.append(P(
    "<b>Evidence:</b> SSH on port 22 offered legacy algorithms, including "
    "SHA-1 key exchange, ssh-dss and older CBC/RC4 cipher options.<br/>"
    "<b>Risk:</b> Medium preliminary. Older cryptographic options can weaken "
    "the security of negotiated connections.<br/><b>Recommendation:</b> "
    "Upgrade the SSH server and disable obsolete key exchange, host-key, "
    "cipher and MAC algorithms."
))
heading("6.3 SMBv1 Enabled")
story.append(P(
    "<b>Evidence:</b> Nmap smb-protocols identified dialect NT LM 0.12 "
    "(SMBv1) on ports 139/445 and labelled it dangerous.<br/>"
    "<b>Risk:</b> High preliminary because SMBv1 is a legacy protocol with "
    "known security weaknesses.<br/><b>Recommendation:</b> Disable SMBv1 "
    "and use supported SMBv2/SMBv3 configurations."
))
heading("6.4 SMB Message Signing Disabled")
story.append(P(
    "<b>Evidence:</b> Nmap smb-security-mode reported "
    "message_signing: disabled and guest account usage.<br/>"
    "<b>Risk:</b> Medium preliminary. Disabled signing can increase exposure "
    "to certain relay or man-in-the-middle scenarios, depending on the "
    "network and authentication configuration.<br/><b>Recommendation:</b> "
    "Enable and enforce SMB signing where appropriate; restrict guest access."
))
heading("6.5 Telnet Service")
story.append(P(
    "<b>Evidence:</b> Port 23 was identified as Linux telnetd.<br/>"
    "<b>Risk:</b> Medium preliminary because Telnet normally sends session "
    "data, including credentials, without encryption.<br/>"
    "<b>Recommendation:</b> Disable Telnet and use SSH for remote administration."
))
heading("6.6 NFS Export")
story.append(P(
    "<b>Evidence:</b> showmount -e reported the export '/' available to '*'."
    "<br/><b>Risk:</b> High preliminary due to broad export scope. This output "
    "does not prove that all clients can read or write the exported filesystem."
    "<br/><b>Recommendation:</b> Avoid exporting the root filesystem; restrict "
    "NFS exports to explicitly authorized client addresses and review permissions."
))

story.append(PageBreak())

# PAGE 5 - WEB AND OTHER SERVICES
heading("7. Web and Additional Service Observations")
heading("7.1 HTTP Server and Technology Disclosure")
story.append(P(
    "<b>Evidence:</b> HTTP on port 80 returned Apache/2.2.8 (Ubuntu) DAV/2 "
    "and PHP/5.2.4-2ubuntu5.10 information. WhatWeb also identified Apache, "
    "PHP and WebDAV. These are old software versions and disclose technology "
    "details to visitors.<br/><b>Risk:</b> Medium preliminary; version "
    "disclosure alone does not prove a remotely exploitable weakness."
    "<br/><b>Recommendation:</b> Upgrade to supported server and PHP releases, "
    "remove unnecessary modules and limit server information disclosure."
))
heading("7.2 Nikto Web Checks")
story.append(P(
    "Nikto reported directory indexing at /icons/, /doc/ and /test/, an "
    "accessible phpinfo.php page, an active HTTP TRACE method, exposed "
    "phpMyAdmin paths, an ETag inode disclosure and several security headers "
    "not observed in the response. These are configuration observations "
    "that should be individually reviewed; they are not all proof of a "
    "successful attack.<br/><b>Recommendation:</b> Remove diagnostic pages, "
    "restrict administrative interfaces, disable unnecessary HTTP methods, "
    "disable directory listing and configure suitable security headers."
))
heading("7.3 SMTP")
story.append(P(
    "<b>Evidence:</b> The default Nmap scripts reported SSLv2 support, weak "
    "cipher options and an expired certificate on the SMTP service at port 25."
    "<br/><b>Risk:</b> Medium preliminary due to legacy transport security."
    "<br/><b>Recommendation:</b> Disable obsolete SSL/TLS protocols and weak "
    "ciphers, install a valid certificate and enforce modern TLS settings."
))
heading("7.4 VNC")
story.append(P(
    "<b>Evidence:</b> Port 5900 was identified as VNC protocol 3.3."
    "<br/><b>Risk:</b> Medium preliminary pending authentication and "
    "configuration review. The version alone does not establish a specific "
    "vulnerability.<br/><b>Recommendation:</b> Restrict VNC to trusted "
    "administrative networks, use secure tunnelling and update the service."
))
heading("7.5 Other Exposed Services")
story.append(P(
    "The scan also identified DNS, RPC, r-services, Java RMI, NFS, database, "
    "IRC, AJP13, Tomcat and X11-related ports. Their presence increases the "
    "system's exposed service surface. Each service should be justified, "
    "patched, access-controlled and disabled if not required. The port scan "
    "alone does not establish that every service is vulnerable."
))
heading("8. Assessment Limitations")
story.append(P(
    "This was a non-exploitation lab assessment. No attempt was made to "
    "obtain unauthorized access, extract data or validate vulnerabilities "
    "through exploitation. Some service versions and configurations may "
    "require further verification. Risk ratings are qualitative preliminary "
    "judgments, not formal CVSS scores."
))

story.append(PageBreak())

# PAGE 6 - PRIORITIES AND CONCLUSION
heading("9. Remediation Priority Plan")
story.append(make_table([
    ["Priority", "Issue", "Recommended action"],
    ["1 - High", "NFS root export available to all clients", "Restrict export clients; remove root export and review permissions."],
    ["2 - High", "Anonymous FTP access", "Disable anonymous login; restrict access and use secure file transfer."],
    ["3 - High", "SMBv1 enabled", "Disable SMBv1 and configure supported SMB versions."],
    ["4 - High", "Outdated Apache/PHP and exposed diagnostic pages", "Upgrade software; remove phpinfo and restrict administrative paths."],
    ["5 - Medium", "Telnet and plaintext FTP", "Replace with encrypted administration and file-transfer protocols."],
    ["6 - Medium", "SMB signing disabled", "Enable signing and review guest access."],
    ["7 - Medium", "Legacy SSH algorithms and SMTP SSLv2", "Upgrade services and disable obsolete cryptographic options."],
    ["8 - Medium", "VNC and other unnecessary services", "Restrict access, update or disable services not required."],
], [23*mm, 57*mm, 73*mm]))
story.append(Spacer(1, 7))
heading("10. Conclusion")
story.append(P(
    "The project provided practical experience in setting up an isolated "
    "virtual lab, testing connectivity, performing passive reconnaissance, "
    "discovering hosts, scanning all TCP ports and identifying service "
    "versions. Selected Nmap scripts, WhatWeb and Nikto helped examine "
    "service configurations and web technologies. The assessment documented "
    "security concerns involving FTP, SMB, NFS, Telnet, SSH, HTTP, SMTP and "
    "VNC, together with recommended improvements."
))
story.append(P(
    "A key lesson was that an open port or software banner is an observation, "
    "not automatic proof of exploitability. Findings must be validated and "
    "prioritized according to exposure and impact. All testing remained "
    "within the authorized virtual lab and stopped at vulnerability analysis."
))
heading("11. Evidence and Supporting Files")
story.append(P(
    "The submission includes six selected screenshots named S1.png to S6.png "
    "and supporting text outputs for network configuration, connectivity, "
    "host discovery, service/version scans, full-port scanning, default "
    "script checks, FTP, SSH, SMB, DNS, WHOIS, WhatWeb, Nikto and challenge "
    "service checks. These files provide the recorded evidence supporting "
    "this report."
))
story.append(Spacer(1, 8))
story.append(P(
    "<b>End of Report</b><br/>"
    "Prepared for EWB AI-Powered Cybersecurity Internship - Batch 4",
    "CenterX"
))

doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(f"PDF created successfully: {OUTPUT}")
