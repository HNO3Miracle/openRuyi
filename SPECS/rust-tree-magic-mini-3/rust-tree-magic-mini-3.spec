# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name tree_magic_mini
%global full_version 3.2.2
%global pkgname tree-magic-mini-3

Name:           rust-tree-magic-mini-3
Version:        3.2.2
Release:        %autorelease
Summary:        Rust crate "tree_magic_mini"
License:        MIT
URL:            https://github.com/mbrubeck/tree_magic/
#!RemoteAsset:  sha256:b8765b90061cba6c22b5831f675da109ae5561588290f9fa2317adab2714d5a6
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(memchr-2/default) >= 2.0.0
Requires:       crate(nom-8/default) >= 8.0.0
Requires:       crate(petgraph-0.8) >= 0.8.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "tree_magic_mini"

%package     -n %{name}+with-gpl-data
Summary:        Determines the MIME type of a file by traversing a filetype tree - feature "with-gpl-data"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tree-magic-db-3/default) >= 3.0.0
Provides:       crate(%{pkgname}/with-gpl-data) = %{version}

%description -n %{name}+with-gpl-data
This metapackage enables feature "with-gpl-data" for the Rust tree_magic_mini crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
