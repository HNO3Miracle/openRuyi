# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name proc-macro-error3
%global full_version 3.1.1
%global pkgname proc-macro-error3-3

Name:           rust-proc-macro-error3-3
Version:        3.1.1
Release:        %autorelease
Summary:        Rust crate "proc-macro-error3"
License:        MIT OR Apache-2.0
URL:            https://github.com/gamma0987/proc-macro-error3
#!RemoteAsset:  sha256:8f0d4471b3436c22106b21913b1dda531558918ae9b7ec55d58aa84b43552233
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(proc-macro-error-attr3-3/default) >= 3.1.1
Requires:       crate(proc-macro2-1/default) >= 1.0.91
Requires:       crate(quote-1/default) >= 1.0.35

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/nightly) = %{version}
Provides:       crate(%{pkgname}/ui-tests) = %{version}

%description
Source code for takopackized Rust crate "proc-macro-error3"

%package     -n %{name}+syn2-error
Summary:        Almost drop-in replacement to panics in proc-macros - feature "syn2-error"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(syn-2) >= 2.0.46
Provides:       crate(%{pkgname}/syn2-error) = %{version}

%description -n %{name}+syn2-error
This metapackage enables feature "syn2-error" for the Rust proc-macro-error3 crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+syn3-error
Summary:        Almost drop-in replacement to panics in proc-macros - feature "syn3-error" and 2 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(syn-3) >= 3.0.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/syn-error) = %{version}
Provides:       crate(%{pkgname}/syn3-error) = %{version}

%description -n %{name}+syn3-error
This metapackage enables feature "syn3-error" for the Rust proc-macro-error3 crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default", and "syn-error" features.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
