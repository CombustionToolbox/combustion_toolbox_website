"""Print layout for figures, validation tables, headings and MATLAB examples."""

import re
from pathlib import PurePosixPath

from docutils import nodes
from sphinx import addnodes


# Print widths are relative to the text column. Keep the web pixel sizes in MyST.
PRINT_WIDTHS = {
    'sketch_normal_shock': '36%',
    'sketch_oblique_shock': '42%',
    'sketch_normal_detonation': '36%',
    'sketch_diagram_detonation': '64%',
    'sketch_rocket': '74%',
    'gui_uifeedback': '52%',
    'chemical_equilibrium_2_fig1': '86%',
    'chemical_equilibrium_2_fig2': '90%',
    'shock_waves_1_fig1': '80%',
    'shock_waves_1_fig2': '86%',
    'shock_waves_2_fig1_theta_weak': '80%',
    'shock_waves_2_fig1_theta_strong': '80%',
    'shock_waves_2_fig1_beta': '80%',
    'shock_waves_2_fig2_beta': '86%',
    'run_validation_ROCKET_CEA_17_molar': '80%',
    'run_validation_ROCKET_CEA_17_properties': '83%',
    'gui_cuadra2024_labels_1': '61%',
    'gui_uipreferences': '90%',
    'gui_uivalidation': '70%',
    'gui_uiabout': '62%',
    'performance_thermo': '72%',
    'validation_thermo': '74%',
}


def register_gui_panels(app, doctree):
    """Keep one figure and caption, with the original screenshots side by side in print."""
    for figure in doctree.findall(nodes.figure):
        if 'gui_cuadra2024_labels_34_vertical' not in figure['names']:
            continue

        vertical = figure[0]
        panels = nodes.paragraph()
        for number, label in ((3, '(a) Mixture composition'), (4, '(b) Custom figures')):
            if panels.children:
                panels += nodes.raw('', r'\hfill', format='latex')
            start = r'\begin{minipage}[t]{0.48\linewidth}\centering '
            panels += nodes.raw('', start, format='latex')
            path = f'/_static/img/cuadra2022/gui_cuadra2024_labels_{number}.pdf'
            panels += nodes.image(uri=path, width='100%', alt=label)
            panels += nodes.raw('', r'\par\small ' + label + r'\end{minipage}', format='latex')

        figure[0:1] = [addnodes.only('', vertical, expr='not latex'),
                       addnodes.only('', panels, expr='latex')]


def compact_table(table):
    """Stack inputs and shorten links without duplicating the HTML case data."""
    group = table[0]
    head = group.next_node(nodes.thead)
    if head is None:
        return
    titles = [cell.astext() for cell in head[0]]
    if titles[0] != 'Case' or titles[-3:-1] != ['Reference code', 'MATLAB script']:
        return

    table['classes'].append('colwidths-given')
    body = group.next_node(nodes.tbody)
    if len(body) > 8:
        table['classes'].append('longtable')
    group['cols'] = 3
    group[:len(titles)] = [nodes.colspec(colwidth=w) for w in (22, 53, 25)]
    head[0][:] = [nodes.entry('', nodes.paragraph('', title))
                  for title in ('Case', 'Mixture and conditions', 'Reference and files')]

    for row in body:
        case, *inputs, reference, scripts, data = row.children
        conditions = nodes.entry()
        for cell in inputs:
            for br in cell.findall(nodes.raw):
                if br.astext() == '<br>':
                    br.replace_self(nodes.Text(', '))
            conditions.extend(cell.children)

        # Leave space above display-style fractions at the top of a cell.
        if r'\dfrac' in inputs[0].astext():
            conditions[0].insert(0, nodes.raw('', r'\rule{0pt}{1.7em}', format='latex'))

        links = nodes.paragraph()
        for cell, label in ((scripts, 'Script'), (data, 'Data')):
            targets = list(cell.findall(nodes.reference))
            for index, link in enumerate(targets, 1):
                if links.children:
                    links += nodes.Text(' / ')
                name = label if len(targets) == 1 else f'{label} {index}'
                link[:] = [nodes.Text(name)]
                links += link
        if links.children:
            reference += links
        row[:] = [case, conditions, reference]


def format_validations(document):
    # Start subsequent groups on fresh pages so their tables fit as a unit.
    chapter = document[0]
    sections = [child for child in chapter if isinstance(child, nodes.section)]
    for section in sections[1:]:
        chapter.insert(chapter.index(section), nodes.raw('', r'\clearpage', format='latex'))

    # Keep a case's two plots together. Two single plots also fit on a page
    # when each has its own heading. Preserve the custom widths of the polar
    # comparison and the static rocket plot.
    for section in sections:
        for case in section.findall(nodes.section, include_self=False):
            images = list(case.findall(nodes.image))
            for image in images:
                if image.get('width') == '1000px':
                    image['width'] = {1: '75%', 2: '83%', 3: '80%'}.get(len(images), '100%')

    for table in document.findall(nodes.table):
        compact_table(table)

    # Chemical subscripts need a text equivalent in PDF bookmarks.
    for title in document.findall(nodes.title):
        for math in title.findall(nodes.math):
            match = re.fullmatch(r'_\{(\d+)\}', math.astext())
            if match:
                tex = rf'\texorpdfstring{{\({math.astext()}\)}}{{{match[1]}}}'
                math.replace_self(nodes.raw('', tex, format='latex'))


def keep_introductions(doctree):
    """Keep short introductions with the lists, tabs or code they introduce."""
    for section in list(doctree.findall(nodes.section)):
        if len(section) > 1 and 'sd-tab-set' in section[1].get('classes', []):
            section.parent.insert(section.parent.index(section),
                                  nodes.raw('', r'\Needspace{12\baselineskip}', format='latex'))

    for lead in list(doctree.findall(nodes.paragraph)):
        if not isinstance(lead.parent, (nodes.section, nodes.container)):
            continue
        if not lead.astext().rstrip().endswith(':'):
            continue
        following = lead.next_node(descend=False, siblings=True)
        if isinstance(following, (nodes.bullet_list, nodes.literal_block, nodes.container)):
            space = 9 if isinstance(following, nodes.container) else 6
            reservation = nodes.raw('', rf'\Needspace{{{space}\baselineskip}}', format='latex')
            lead.parent.insert(lead.parent.index(lead), reservation)


def format_latex(app, doctree, docname):
    if app.builder.format != 'latex':
        return

    for figure in doctree.findall(nodes.figure):
        for image in figure.findall(nodes.image):
            width = PRINT_WIDTHS.get(PurePosixPath(image['uri']).stem)
            if width:
                image['width'] = width

    for document in doctree.findall(addnodes.start_of_file):
        if document['docname'] == 'validations':
            format_validations(document)
        elif document['docname'] == 'references':
            # Sphinx collects the citations at the end and prints its own heading.
            chapter = document[0]
            if isinstance(chapter[0], nodes.title) and doctree.next_node(nodes.citation):
                chapter.remove(chapter[0])

    keep_introductions(doctree)

    # Use Sphinx's code wrapping for lists of fully qualified MATLAB calls.
    for note in doctree.findall(nodes.admonition):
        if 'admonition-examples' not in note['classes']:
            continue
        for items in list(note.findall(nodes.bullet_list)):
            lines = [item[0].rawsource for item in items
                     if len(item) == 1 and isinstance(item[0], nodes.paragraph)]
            if len(lines) == len(items) and all(
                    re.match(r'^\w+\s*=\s*combustiontoolbox\.', line) for line in lines):
                code = '\n'.join(lines)
                items.replace_self(nodes.literal_block(code, code, language='matlab'))


def setup(app):
    # Register both alternatives before Sphinx collects images at priority 500.
    app.connect('doctree-read', register_gui_panels, priority=400)
    app.connect('doctree-resolved', format_latex)
    return {'env_version': 1, 'parallel_read_safe': True, 'parallel_write_safe': True}
