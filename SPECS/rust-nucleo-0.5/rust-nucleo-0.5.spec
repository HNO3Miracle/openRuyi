# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name nucleo
%global full_version 0.5.0
%global pkgname nucleo-0.5

Name:           rust-nucleo-0.5
Version:        0.5.0
Release:        %autorelease
Summary:        Rust crate "nucleo"
License:        MPL-2.0
URL:            https://github.com/helix-editor/nucleo
#!RemoteAsset:  sha256:5262af4c94921c2646c5ac6ff7900c2af9cbb08dc26a797e18130a7019c039d4
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

# codex reads the ranked matches directly; not in a release yet.
Patch1000:      1000-Expose-match-objects-from-the-snapshot.patch

BuildRequires:  rust-rpm-macros

Requires:       crate(nucleo-matcher-0.3/default) >= 0.3.1
Requires:       crate(parking-lot-0.12/arc-lock) >= 0.12.1
Requires:       crate(parking-lot-0.12/default) >= 0.12.1
Requires:       crate(parking-lot-0.12/send-guard) >= 0.12.1
Requires:       crate(rayon-1/default) >= 1.7.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "nucleo"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
