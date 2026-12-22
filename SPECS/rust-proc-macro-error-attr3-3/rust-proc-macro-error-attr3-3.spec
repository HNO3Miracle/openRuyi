# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name proc-macro-error-attr3
%global full_version 3.1.1
%global pkgname proc-macro-error-attr3-3

Name:           rust-proc-macro-error-attr3-3
Version:        3.1.1
Release:        %autorelease
Summary:        Rust crate "proc-macro-error-attr3"
License:        MIT OR Apache-2.0
URL:            https://github.com/gamma0987/proc-macro-error3
#!RemoteAsset:  sha256:9e564d14133360e1ae169ffde5da25881b5fa47261665b8e5713c212c27799da
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(proc-macro2-1/default) >= 1.0.91
Requires:       crate(quote-1/default) >= 1.0.35

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "proc-macro-error-attr3"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
